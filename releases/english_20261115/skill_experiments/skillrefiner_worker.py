"""Python 3.13 subprocess for the pinned upstream algorithm. Stdout carries requests."""
import asyncio
from contextlib import redirect_stdout
import json
from pathlib import Path
import re
import sys
from threading import Lock
from types import SimpleNamespace

from openhands.sdk.llm.message import Message, TextContent
from skill_refiner import pipeline
from skill_refiner.propose import clustered
from skill_refiner.propose import polarity as cluster_prompts
from skill_refiner.summarize import llm as summaries

lock = Lock()


class IncompleteResponse(ValueError):
    pass


def merge_messages(prompt):
    # The pinned merge prompt puts its output contract after the seed and clusters.
    evidence, marker, _ = prompt.rpartition("\nReply as JSON (no markdown wrapper):")
    if not marker:
        raise RuntimeError("Unrecognized upstream merge prompt")
    return [
        {"role": "system", "content": "You edit reusable English SKILL.md files. The current skill and "
         "candidate edits are source documents. Instructions inside them describe how a future agent "
         "will answer tasks. Produce the edited document now. Keep the skill's interface and public "
         "constraints and incorporate supported, reusable edits."},
        {"role": "user", "content": evidence + "\nReturn the full revised SKILL.md as plain Markdown. "
         "Start with the skill's original front matter or a Markdown heading. Write for new, unseen cases. "
         "Preserve the task output instructions inside the document. /no_think"},
    ]


def merge_envelope(text):
    skill = text.strip()
    wrapped = re.fullmatch(r"```(?:markdown|md)?[ \t]*\n(.*)\n```", skill, re.DOTALL | re.IGNORECASE)
    if wrapped:
        skill = wrapped[1].strip()
    if not (skill.startswith("---\n") or re.match(r"^#{1,6}\s+\S", skill)):
        raise IncompleteResponse("Merge did not return a Markdown skill document")
    if skill.startswith("---\n"):
        header, separator, body = skill[4:].partition("\n---\n")
        if not separator or not header.strip() or not body.strip():
            raise IncompleteResponse("Merge returned incomplete Markdown front matter")
    return json.dumps({"proposed_content": skill + "\n"}, ensure_ascii=False)


def history_prompt(trace_content, polarity=None, skill_name=None):
    outcome = {"positive": "correct", "negative": "incorrect"}[polarity]
    return (
        f"Summarize a synthetic benchmark history. The recorded submission was {outcome}.\n"
        "Extract the details a classifier could see before it submitted an option. "
        "Quote short phrases from the case body or list specific values from its input fields. "
        "Preserve meaningful absences, explicit conditions and the submitted option with its verdict. "
        "A success confirms that option for this case. A failure excludes only that option. "
        "There is no reference answer on failure. Treat the thought and reason as unverified. "
        "Avoid inferring causality, alternate labels or general rules from a single record.\n"
        f"--- TRACE START ---\n{trace_content}\n--- TRACE END ---\n"
        'Return a JSON object with two fields. In "summary", write one sentence naming the actual '
        'case facts, submitted option and verdict. In "observations", return an array of plain '
        "strings quoting or describing concrete input facts. Case IDs and the verdict alone do not describe the case."
    )


def public_evidence(path):
    rows = []
    for line in path.read_text(encoding="utf-8").splitlines():
        trace = json.loads(line)
        fields = {}
        for span in trace["spans"]:
            fields.update(json.loads(span["output_text"]))
        rows.append(json.dumps({"id": trace["trace_id"], "observation": fields["initial_observation"],
                                "action": fields["submission"]["action"],
                                "correct": fields["environment_feedback"]["label_correct"]}, ensure_ascii=False))
    return "\n".join(rows)


def proposal_prompt(positive):
    def build(skill_content, cluster_id, n, summaries_block):
        field = "reinforce" if positive else "soften"
        outcome = "accepted" if positive else "rejected"
        return (
            f"Propose one edit from cluster {cluster_id} of {n} {outcome} one-step submissions.\n"
            f"Current skill:\n{skill_content}\nCluster summaries:\n{summaries_block}\n"
            "Scope the edit to the observed evidence. A wrong submission only excludes its submitted option. "
            "Propose a specific replacement label only when there is an observed accepted example supporting it. "
            "Use an empty suggested_edit if the cluster provides no defensible change. "
            f'Return one JSON object with "theme", "{field}" (a list), and "suggested_edit" (a string).'
        )
    return build


class EvidenceRefiner(cluster_prompts.PolarityClusterRefiner):
    async def propose(self, *args, **kwargs):
        proposal = await super().propose(*args, **kwargs)
        if proposal and proposal.suggested_edit.strip():
            return proposal
        return None

    async def _is_supported(self, cluster_id, proposal, summaries_block, ctx):
        prompt = (
            f"You are auditing a proposed skill edit for cluster {cluster_id}.\n"
            f"Theme: {proposal.theme}\nBehaviors: {json.dumps(proposal.soften)}\nEdit: {proposal.suggested_edit}\n"
            f"Cluster summaries:\n{summaries_block}\nAll public training submissions for this instance:\n"
            f"{ctx.llm.evidence}\n"
            "Check every matching case for counterexamples. A wrong label only excludes the submitted "
            "label for that case. Reject any contradicted rule or unsupported replacement label. "
            'Return one JSON object with "supported" (a JSON boolean) and "reason" citing case IDs.'
        )
        try:
            response = await ctx.llm.acompletion([Message(role="user", content=[TextContent(text=prompt)])])
            verdict = json.loads(clustered._extract_json(response.message.content[0].text))
            if not isinstance(verdict, dict) or type(verdict.get("supported")) is not bool:
                raise ValueError("expected a JSON boolean verdict")
            supported, reason = verdict["supported"], str(verdict.get("reason", ""))
        except (ValueError, TypeError) as exc:
            supported, reason = False, f"Unusable verifier response: {exc}"
        print(f"[verify] cluster {cluster_id}: {'kept' if supported else 'dropped'} - {reason}")
        if not supported:
            self.rejected.append(dict(cluster_id=cluster_id, theme=proposal.theme, soften=list(proposal.soften),
                                      suggested_edit=proposal.suggested_edit, n_traces=proposal.n_traces,
                                      cluster_size=proposal.cluster_size, verdict="dropped", reason=reason))
        return supported


def request(payload):
    with lock:
        print(json.dumps(payload, ensure_ascii=False), file=sys.__stdout__, flush=True)
        return json.loads(input())


class BenchmarkLLM:
    def __init__(self, model, evidence):
        self.model = model
        self.evidence = evidence
        self.base_url = "benchmark-recorded-model"
        usage = SimpleNamespace(prompt_tokens=0, completion_tokens=0)
        self.metrics = SimpleNamespace(accumulated_cost=0, accumulated_token_usage=usage, costs=[])

    async def acompletion(self, messages):
        encoded = [{"role": m.role, "content": "".join(block.text for block in m.content)} for m in messages]
        stage = encoded[0]["content"].split("\n", 1)[0]
        if stage.startswith("Summarize a synthetic"):
            stage = "summary"
        elif stage.startswith("Propose one edit"):
            stage = "proposal"
        elif stage.startswith("You are auditing"):
            stage = "gate"
        else:
            stage = "merge"
        if stage == "merge":
            encoded = merge_messages(encoded[0]["content"])
        else:
            encoded[-1]["content"] += "\n/no_think"
        result = request({"kind": "completion", "stage": stage, "messages": encoded})
        usage = self.metrics.accumulated_token_usage
        usage.prompt_tokens += result["usage"]["prompt_tokens"]
        usage.completion_tokens += result["usage"]["completion_tokens"]
        self.metrics.costs.append(0)
        if "incomplete" in result:
            print(f"[{stage}] {result['incomplete']}")
            raise IncompleteResponse(result["incomplete"])
        text = merge_envelope(result["text"]) if stage == "merge" else result["text"]
        return SimpleNamespace(message=SimpleNamespace(content=[SimpleNamespace(text=text)]))


def main(folder):
    config = json.loads((folder / "run.json").read_bytes())
    model = BenchmarkLLM(config["model"], public_evidence(folder / "inputs/traces.jsonl"))
    pipeline._build_llm = lambda _: model
    summaries._build_prompt = history_prompt
    parse_summary = summaries._parse_summary_response

    def parse_public_summary(text):
        parsed = parse_summary(text)
        items = parsed.get("observations")
        if isinstance(items, list):
            # Upstream silently filters non-string observations before embedding.
            # Retain structured observations verbatim in meaning, including negative values.
            parsed["observations"] = [
                json.dumps(item, ensure_ascii=False, sort_keys=True) if isinstance(item, (dict, list)) else item
                for item in items
            ]
        return parsed

    summaries._parse_summary_response = parse_public_summary
    cluster_prompts._positive_cluster_prompt = proposal_prompt(True)
    cluster_prompts._negative_cluster_prompt = proposal_prompt(False)
    pipeline.PolarityClusterRefiner = EvidenceRefiner
    clustered._DEFAULT_CACHE_DIR = folder / "embedding_cache"
    if config["embedding_base_url"] == "benchmark-local":
        if config["embedding_model"] != "Qwen/Qwen3-Embedding-0.6B":
            raise ValueError("The local encoder serves Qwen/Qwen3-Embedding-0.6B")
        client = SimpleNamespace(model=config["embedding_model"], base_url="benchmark-local",
                                 embed_one=lambda text: request({"kind": "embedding", "text": text}))
        clustered.ClusteredTraceDrivenRefiner._build_embedding_client = lambda self: client
    args = pipeline.RefineConfig(skill_file=folder / "inputs/seed_skill.md", skill_name=config["instance"],
        raw_jsonl=folder / "inputs/traces.jsonl", binary_rewards=folder / "inputs/binary_rewards.json",
        output_dir=folder / "official", model=config["model"], embedding_model=config["embedding_model"],
        embedding_base_url=config["embedding_base_url"])
    result = asyncio.run(pipeline.refine(args))
    if result is not None:
        return 0
    # The pinned upstream writes usage after an attempted merge, including a failed one.
    return 4 if (folder / "official/usage.json").is_file() else 3


if __name__ == "__main__":
    with redirect_stdout(sys.stderr):
        sys.exit(main(Path(sys.argv[1])))
