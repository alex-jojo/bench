"""Select five frozen training skills per public question using Qwen3-Embedding-0.6B by default."""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

from .__main__ import load_config
from .adapters import create_adapter, read
from .model import save
from .qwen_embedding import WEIGHTS, INSTRUCTION, POOLING, QwenEncoder
from .qwen_merge20 import ENGLISH_SEEDS, merge_input
from workflow_dependency_env.runner import joined_skills


ROOT = Path(__file__).resolve().parents[1]
STORAGE = ROOT / "storage"
PYRAMID = STORAGE / "skill_pyramid"
BGE = Path("/media/public/models/huggingface/BAAI/bge-m3")
LEGACY = ROOT / "workshop_suite12_gpu6_20261109_v1/runtime"
WORKFLOW_DATA = STORAGE / "workshop/suites/w01_suite12_four_gpu6_20261109_v1/data"
PREPARED = {
    "mail_mixed": PYRAMID / "mail_core12_english_v1/prepared",
    **{env: ENGLISH_SEEDS / env / "prepared" for env in ("puzzle", "pr01_suite", "workflow_dependency")},
}


def adapter_for(env):
    if env == "workflow_dependency":
        # Use the archived Episode implementation and its own W01-W12 dataset.
        sys.path.append(str(LEGACY))
        from suite_adapter import SuiteAdapter
        return SuiteAdapter(WORKFLOW_DATA)
    config_name = {"mail_mixed": "mail_mixed", "puzzle": "puzzle", "pr01_suite": "pr01_af_twelve.example"}[env]
    cfg = load_config(ROOT / "skill_experiments/configs" / (config_name + ".json"))
    return create_adapter(env, cfg["data"], cfg["prompt_dir"])


def public_text(env, row):
    if env == "mail_mixed":
        email = row["initial_observation"]["email"]
        return f"Sender role: {email['from']['role']}\nSubject: {email['subject']}\n\n{email['body']}"
    state = row["initial"]
    if env == "pr01_suite":
        profile = state["application"]["profile"]
        return "\n".join(f"{k}: {profile[k]}" for k in sorted(profile))
    resources = json.dumps(state["resources"], ensure_ascii=False, sort_keys=True)
    return f"Target: {state['target']}\nStarting stock: {state['starting_stock']}\nResources: {resources}"


def puzzle_text(board, button, tiles):
    tile = tiles[button]
    return f"Click glyph {tile['glyph']}; button {button} at row {tile['row']}, column {tile['column']}. Board before click: {board}."


def retrieval_inputs(env, adapter, iid, questions, sources, match):
    if env == "puzzle":
        layout = read(adapter.root(iid) / "public/layout.json")
        tiles = {tile["button"]: tile for tile in layout["tiles"]}
        queries = [puzzle_text(q["before"], q["button"], tiles) for q in questions]
    else:
        queries = [public_text(env, q) for q in questions]
    if match == "skill":
        return queries, {s["id"]: [Path(s["path"]).read_bytes().decode()] for s in sources}
    if env == "puzzle":
        keys = {}
        for trace in adapter.pack(iid)["trajectories"]:
            keys[trace["id"]] = [
                puzzle_text(step["before"]["colors"], step["action"]["button"], tiles)
                for step in trace["steps"] if step["action"]["name"] == "click"
            ]
    else:
        keys = {adapter.training_id(row): [public_text(env, row)] for row in adapter.training(iid)}
    if set(keys) != {s["id"] for s in sources} or not all(keys.values()):
        raise ValueError(f"Training keys do not match the twenty frozen skill IDs for {iid}")
    return queries, keys


class DenseEncoder:
    def __init__(self, weights, threads):
        import torch
        from transformers import AutoModel, AutoTokenizer
        torch.set_num_threads(threads)
        self.tokenizer = AutoTokenizer.from_pretrained(weights, local_files_only=True)
        self.model = AutoModel.from_pretrained(weights, local_files_only=True, add_pooling_layer=False).eval()
        self.cache = {}

    def encode_queries(self, texts):
        return self.encode(texts)

    def encode(self, texts):
        import torch
        missing = list(dict.fromkeys(t for t in texts if t not in self.cache))
        # Padding by length keeps CPU work small without truncating any text.
        missing.sort(key=len)
        with torch.inference_mode():
            for i in range(0, len(missing), 12):
                batch = missing[i:i + 12]
                tokens = self.tokenizer(batch, padding=True, truncation=False, return_tensors="pt")
                if tokens["input_ids"].shape[1] > 8192:
                    raise ValueError("Input exceeds BGE-M3's 8192-token limit")
                cls = self.model(**tokens).last_hidden_state[:, 0].float()
                vectors = torch.nn.functional.normalize(cls, dim=1)
                if vectors.shape[1] != 1024 or not torch.isfinite(vectors).all() or (cls.norm(dim=1) == 0).any():
                    raise ValueError("Invalid BGE-M3 dense embedding")
                self.cache.update(zip(batch, vectors.unbind()))
        return torch.stack([self.cache[t] for t in texts])


def context(env, selected, sources):
    parts = []
    for ident in sorted(selected):
        source = sources[ident]
        raw = Path(source["path"]).read_bytes()
        if hashlib.sha256(raw).hexdigest() != source["sha256"]:
            raise ValueError(f"Frozen skill has changed: {source['path']}")
        parts.append((ident, raw.decode("utf-8")))
    if env == "workflow_dependency":
        return joined_skills(parts)
    return "\n\n".join(f'<trajectory_skill id="{ident}">\n{text}\n</trajectory_skill>' for ident, text in parts)


def rank_top5(queries, keys, encoder):
    ids = sorted(keys)
    texts = [text for ident in ids for text in keys[ident]]
    similarities = encoder.encode_queries(queries) @ encoder.encode(texts).T
    blocks = similarities.split([len(keys[ident]) for ident in ids], dim=1)
    maxima = [block.max(dim=1) for block in blocks]
    rankings = []
    for i in range(len(queries)):
        ranks = [{"id": ident, "cosine": float(best.values[i]), "key_index": int(best.indices[i])}
                 for ident, best in zip(ids, maxima)]
        ranks.sort(key=lambda r: (-r["cosine"], r["id"]))
        rankings.append(ranks[:5])
    return rankings


def retrieve_group(env, adapter, group, prepared, hashes, encoder, match, out):
    iid = group["instance"]
    _, sources = merge_input(prepared, hashes, group, "")
    indexed = {s["id"]: s for s in sources}
    questions = adapter.questions(iid)
    if len(questions) != 12 or len({q["id"] for q in questions}) != 12:
        raise ValueError(f"Expected twelve distinct public questions in {iid}")
    queries, keys = retrieval_inputs(env, adapter, iid, questions, sources, match)
    folder = out / env / iid
    save(folder / "SOURCES.json", {"receipt": str(prepared / "PREPARED.json"), "group": group,
                                   "skills": sources, "retrieval_keys": keys})
    rows = []
    for q, query, ranks in zip(questions, queries, rank_top5(queries, keys, encoder)):
        selected = [r["id"] for r in ranks]
        body = context(env, selected, indexed)
        rel = Path(env) / iid / q["id"] / "TASK_SKILL.md"
        save(out / rel, body)
        rows.append({"environment": env, "instance": iid, "question_id": q["id"], "query": query,
                     "top5": ranks, "context_path": rel.as_posix(),
                     "context_sha256": hashlib.sha256(body.encode()).hexdigest()})
    save(folder / "RANKINGS.json", rows)
    return rows


def retrieve(args):
    legacy = args.model.resolve() == BGE.resolve()
    encoder = (DenseEncoder if legacy else QwenEncoder)(args.model, args.threads)
    args.out.mkdir(parents=True, exist_ok=False)
    all_rows = []
    for env, prepared in PREPARED.items():
        adapter = adapter_for(env)
        receipt = read(prepared / "PREPARED.json")
        groups = sorted((g for g in receipt["groups"] if g["environment"] == env), key=lambda g: g["instance"])
        if len(groups) != 12 or {g["instance"] for g in groups} != set(adapter.instances()):
            raise ValueError(f"Incomplete suite: {env}")
        for group in groups:
            if group["status"] != "ready" and not (env == "workflow_dependency" and
                    group["instance"] == "W12" and group["status"] == "ready_legacy"):
                raise ValueError(f"Unusable source group: {group}")
            all_rows.extend(retrieve_group(env, adapter, group, prepared, receipt["prepared_hashes"],
                                           encoder, args.match, args.out))
            print(f"Retrieved {group['key']} ({len(all_rows)} questions)", flush=True)
    save(args.out / "retrieval.jsonl", "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in all_rows))
    save(args.out / "RETRIEVAL.json", {"method": "BGE-M3 dense, CLS, L2 normalized, cosine" if legacy else f"Qwen3-Embedding-0.6B, {POOLING}",
         "query_instruction": None if legacy else INSTRUCTION,
         "match": args.match, "k": 5, "model_path": str(args.model.resolve()), "questions": len(all_rows),
         "instances": sum(len({r["instance"] for r in all_rows if r["environment"] == e}) for e in PREPARED),
         "tie_break": "ascending training ID", "context_order": "ascending training ID",
         "workflow_dataset": str(WORKFLOW_DATA), "score_aggregation": "max over keys of the same skill"})


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True, help="Fresh output directory")
    parser.add_argument("--match", choices=("skill", "situation"), default="skill",
                        help="Rank frozen skill texts (default), or the public training situations that produced them")
    parser.add_argument("--model", type=Path, default=WEIGHTS)
    parser.add_argument("--threads", type=int, default=6)
    args = parser.parse_args()
    retrieve(args)


if __name__ == "__main__":
    main()
