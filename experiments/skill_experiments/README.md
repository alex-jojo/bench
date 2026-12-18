# Shared skill experiments

See [SkillState](../../algorithm/README.md) for incremental skill induction across the four families.

## Shared Qwen prompts

[The induction template](induction_prompts.py) defines how Qwen interprets one trajectory (`qwen_twenty`) or compares all twenty together (`qwen_one`). The balanced Boolean classifiers, multi-select tasks, interactive gift packing, supplier review, room setup and letters, board prediction, workshop and component installation use it with their own public task and feedback descriptions. Each call reads evidence from one instance. A single-trajectory skill sees only its selected record, including the recorded intermediate feedback.

During evaluation, the first user message with a learned skill is a JSON object containing the current observation and `reference_context` with `{"kind":"skill","content":"<skill text>"}`. The system message describes the task and response protocol. This also applies to multi-turn tool episodes, where later messages continue the same conversation. Each execution protocol owns its answer format. For example, Boolean classification expects one `label`, multi-select expects a `selected` array, and board prediction expects `next_state`. Within the balanced Boolean and multi-select protocols, baselines share the executor system message. The user message carries the current case and the condition's reference material. For comparisons using the new induction prompts, generate fresh skills in a new run directory and use the same frozen set of twenty for each downstream method being compared.

## Mixed mail and Trace2Skill

`MixedMailAdapter` validates twenty synthetic records per instance (ten correct, ten incorrect), their `LABEL_CONTRACT.json` hash and explicit `label_correct` and `task_success` fields. It sends them to the corresponding success and failure analyzers and the pinned Combined evolver. `mail` and `mail_mixed` select the same MX suite.

The `tasks/boolean/email-priority/source/prompts/mail_mixed_english_v4_trace2skill` profile supplies the email-specific induction guidance, test prompts and analysis prompts. Balanced MX induction combines that guidance with the shared Qwen template. In all four Boolean environments, Trace2Skill receives the six public fact definitions, ordered conditions, default branch and allowed condition syntax during trajectory analysis, MAP, MERGE, translation and verification. The routing and hotel adapters use the executor's public definitions, including the routing path examples and hotel time thresholds. `profile_manifest.json` documents template origins and hashes. Only given-rules calls and grading use the private policies or answers.

`configs/mail_mixed.json` selects MX01–MX12 with twelve tests and twenty histories per instance. It enables six conditions by default. Use `--conditions` to select a subset. Shared extraction uses 16,384 output tokens per call by default, and held-out evaluation uses 8,192 per turn.

```bash
python -B -m skill_experiments prepare --config experiments/skill_experiments/configs/mail_mixed.json --out results/mail_mixed_prepare_NEW
python -B -m unittest skill_experiments.test_mixed_mail -v
```

`prepare` checks CPU inputs. Configure endpoints explicitly to start inference.

Dataset fixtures and shared source are available from the repository root. Model weights, outputs and optional historical fixtures are machine-specific. Configure them before running.

`tokenization.py` supplies shared token counting. Puzzle source snapshots include the environment and instance configs.

Puzzle uses `english_transition_v3_format`. The earlier short mail prompt is available in the historical checkout. For Qwen Merge20 and native SkillPyramid see the [email guide](../../tasks/boolean/email-priority/README.md).

Adapters specify data, messages, interactions, termination and grading. The shared runner handles request recording, preflight, skill freezing, failure handling and reporting.

`configs/pr01_af_twelve.example.json` runs the twelve-organization supplier task with the pinned Trace2Skill upstream. Workflow uses `tasks/dependency/workshop/source/configs/run.example.json` with its own multistep execution, process scoring and replay audits. Both use the original Combined evolution and pass parsed analysis items to the evolution stage.

| Condition | Information for one instance | Extraction |
| --- | --- | --- |
| `direct` | Public interface and current question | None |
| `given_rules` | Full policy | None |
| `direct20` | All twenty historical records | None |
| `qwen_one` | One skill from all twenty records | One call |
| `qwen_twenty` | Twenty independent training skills for downstream methods | Twenty calls |
| `trace2skill` | Complete upstream skill directory | Analysis, MAP, MERGE, translation and verification |

Use the shared evaluator for all scored conditions. Generate the twenty individual skills with the family extraction command. Each test starts fresh.

## Implementation

| File | Responsibility |
| --- | --- |
| `pipeline.py` | Conditions, instance isolation, failure states and summaries |
| `model.py` | Token preflight, first-response recording and runtime identity |
| `trace2skill.py`, `analysis_reports.py` | Upstream evolution, analysis parsing and audit |
| `adapters.py`, `puzzle_adapter.py` | Environment sessions, messages and scoring |
| `audit.py` | Replay and context/skill-byte checks |
| `configs/` | Example experiment configurations |

The pipeline freezes data and prompts, checks fixed requests, prepares or extracts skills, freezes complete outputs, executes independent cases, replays raw responses and summarizes results.

Success analysis uses the upstream parser first. The shared `shared_success_report_titles_v2` policy also recognizes grouped inline titles and numbered items with an explicit standalone bold title. It restores the heading syntax and parses the complete report again. Missing title text, descriptions or content cause extraction to fail. Grouped error reports retain the `shared_analysis_error_grouped_v1` policy. The raw report, parse receipt and separately saved normalized text preserve the audit trail.

When local Markdown references fail validation, each environment's verification request includes applicable patch examples derived from the current skill files. Repeated broken links get one operation per occurrence. The upstream verifier applies the model's patch and checks the resulting directory before freezing the skill.

The shared conditions retain each environment's protocol:

| Interface | Email | Historical single-organization PR01 |
| --- | --- | --- |
| Tests | 12 instances × 12 | 1 instance × 12 |
| Training per instance | 10 correct, 10 incorrect | 12 successes, 8 failures |
| Episode | One email, one submission | Inspect and report, up to 12 calls |
| Action | `thought` and `action/name/arguments` | `tool` and `arguments` |
| Public test feedback | Correctness of submission | Observations with rewards and applicability hidden |
| Main metric | Correct priority | Complete task success |
| Additional metric | — | Required-check completion |

An incorrect email submission excludes only that class. Supplier material defects and check applicability are independent.

## Run

Prepare the fixed inputs locally using the configured tokenizer:

```powershell
python -B -m skill_experiments prepare --config experiments/skill_experiments/configs/pr01.json --out output/fresh_pr01_prepare
python -B -m skill_experiments prepare --config experiments/skill_experiments/configs/mail.json --out output/fresh_mail_prepare
python -B -m skill_experiments prepare --config experiments/skill_experiments/configs/puzzle.json --out output/fresh_puzzle_prepare
```

Preflight uses the Qwen3-4B tokenizer. Each input plus its output reservation must fit the context limit. The runner checks actual skills, evolution requests and interaction histories again before dispatch.

Copy the configuration and set `data`, `tokenizer`, `upstream` and `out` relative to that file. Supply the test and extraction endpoints:

```json
{
  "endpoints": {
    "test": {"base_url": "http://127.0.0.1:18006/v1", "gpu_index": 6, "gpu_uuid": "YOUR-GPU-UUID"},
    "extraction": {"base_url": "http://127.0.0.1:18006/v1", "gpu_index": 6, "gpu_uuid": "YOUR-GPU-UUID"}
  }
}
```

The two phases can share a service. The runner checks service readiness, physical GPU and UUID, context/output limits and the runtime identity on each response. Start and allocate services separately.

```bash
python -B -m skill_experiments run --config local-config.json
python -B -m skill_experiments run --config local-config.json --instances MX01 MX02 --conditions direct qwen_one
python -B -m skill_experiments audit --config local-config.json
```

`prepare` and `run` each take a fresh output directory. `run` prepares its own inputs. Preserve earlier runs independently for replay.

Trace2Skill requires a clean checkout at `3d0b52a140f002a512930252b613c49048f7d5ac`. The upstream success/mixed evolvers reduce twenty analyses through twenty MAPs and a four-to-one merge. Translation, verification, reference creation and all internal requests remain recorded. Partial evolutions are ineligible for testing.

## Failures and reporting

Incomplete extraction (including open reasoning or empty final text) skips that condition for the instance. Twenty-skill runs require all twenty. HTTP or uncertain dispatch records `FATAL` and stops. Context overruns stop before dispatch. The environment grades malformed test output using its normal rules. `AGGREGATE` distinguishes planned and skipped cases and failed extractions from accuracy on executed cases. PR01 also reports process completion separately.

```text
out/
  manifest.json / PREFLIGHT.json
  provenance/                     frozen data, prompts and source
  prepared/                       fixed model messages
  calls/000001/                   requests, first responses, reasoning and final text
  conditions/<condition>/instances/<instance>/
    SKILL.md / FROZEN.json
    individual_skills/ or trace2skill/
    cases/<id>/STEPS.json / RESULT.json
    METRICS.json
  RESULTS.json / AGGREGATE.json / SUMMARY.md
  CALL_LEDGER.json / AUDIT.json / COMPLETE.json
```

Tests receive the complete skill and its references. Generated scripts are included as text. Replay checks source and prompt hashes against the frozen run.

## Offline coverage

The deterministic tests exercise all six conditions. With pinned upstream present, they also cover twenty analyses, twenty MAPs, five MERGEs, translation, reference creation and full-directory loading. See [the test guide](TESTING.md).

## Trace2Skill patch protection

The bench adapter records `trace2skill-protected-root-v1` in `SKILL_BUNDLE.json`.
MAP and MERGE can combine intermediate proposals before the adapter checks the
final edits. If a patch would create or delete the existing `SKILL.md`, the
adapter asks for one correction covering only those operations. This request
uses the verification budget and counts toward the extraction call cap.
The adapter retains the other edits and checks that the proposed creation
content survives an in-memory application. An invalid correction stops
extraction before the write. A separate check protects the original YAML
frontmatter across the whole set of file writes.

Verification sees the current Markdown headings. When an append operation
differs only in heading level, the adapter resolves it only if the title has
one exact match. See `evolution/PATCH_GUARD.json` for interventions and the
call ledger for the original responses. The adapter checks English output
before passing it to the next stage and records truncated or incomplete
responses under `incomplete_outputs/` without retrying that call.

## Trace2Skill reference and evidence repair (2026-11-09)

The clean pinned upstream checkout remains unchanged. The shared adaptation
preserves complete model patches, resolves Markdown links with markdown-it-py
(available in the cll environment), and validates the staged file graph. Missing
targets and unlinked new Markdown files are reported to the existing verification
loop with their original file bodies retained. Invalid drafts are never frozen.
Root-relative guessing by basename is not performed. Reference-style links,
anchors, nested document paths and URI-escaped names share the same resolver.

MAP and MERGE use the pinned Trace2Skill message builders. For reference errors,
the routing, hotel and checkout verification profiles append example edits drawn
from the current skill draft to the upstream verification message. Evolution receives only the
original parsed analysis items and upstream skill/patch inputs. No additional
raw trajectories, layout records or semantic rule validator are added. The
earlier evidence-input enhancement was removed on 2026-11-09 at the user's
direction; it is not retained as an optional mode.

Shared-pipeline skill generation defaults to 16384 output
tokens in every environment: all-trajectory induction, each individual skill,
and Trace2Skill analysis, MAP, MERGE, translation and verification. This output
budget includes native thinking and the final answer. Optional `analysis_tokens`
and `verification_tokens` fall back to `extraction_tokens`; explicit overrides
remain supported for matching historical configurations. The context window
is 32768 and held-out turns default to 8192 output tokens across all four families. Service-cap checks, fixed analysis preflight,
request recording and replay auditing use the same phase budget selection.
Old results require their matching frozen source; do not replay or resume them
using this changed implementation. Existing running deployment copies are not
modified by edits to the main repository.
