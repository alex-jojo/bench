# Boolean rule classification

In the `bool` family, the model reads one complete observation and submits one of four labels. Each instance defines six Boolean facts, three ordered conditions and a default label. The first true condition determines the label. If all three conditions are false, the instance uses its default.

| Environment | Input | Output | Balanced dataset |
| --- | --- | --- | --- |
| [MX · Email priority](../email-priority/README.md) | One email | Priority P0–P3 | [MX01–MX12](../../../storage/balanced_mail_order_en_v1/mail/instances/) |
| [OD · Checkout promotions](../checkout-promotions/README.md) | One order | Checkout promotion | [OD01–OD12](../../../storage/balanced_mail_order_en_v1/order/instances/) |
| [CO · Code review routing](../code-review-routing/README.md) | One changed file path | Owning team | [CO01–CO12](../code-review-routing/source/data12_balanced/) |
| [HT · Hotel booking](../hotel-booking/README.md) | One business trip | Contract hotel | [HT01–HT12](../hotel-booking/source/public/en/) |

For example, [store OD01](../../../storage/balanced_mail_order_en_v1/order/instances/OD01/author/policy.json) awards double points if the customer is a member and the order includes a store-brand item. If that rule matches, the decision is complete even when a later rule also matches.

Each environment has 12 instances, each with 20 historical submissions and 12 held-out cases. A successful historical submission confirms the submitted label. A failed submission rules out that label for the observation. The four environments contain 576 held-out instance–case pairs in total.

The [archived Qwen3-4B evaluation](../../../archives/standalone-evaluators/tasks/boolean/suite/evaluations/2026-11-23/README.md) includes the exact Direct and Given Rules prompts, per-case submissions and scores before and after the prompt clarifications. [Skill trajectory examples](examples/) show one historical submission from each environment.

## Native prompts and scoring

All balanced Boolean prompts for Qwen induction, merge and evaluation begin their system message with the same public block for the instance: the task, six fact definitions, condition syntax, decision order, feedback semantics, history provenance and four allowed labels. Stage-specific output instructions follow. Each evaluation user message contains the domain input and a final `reference_context` field. Only this field varies across methods. It contains the ordered instance policy, the twenty historical submissions, the pooled skill, the merged skill or the five retrieved skills. Direct evaluation uses an empty reference. Qwen induction receives one or twenty compact history records without repeated task descriptions or option lists. Learned text is passed to the evaluator verbatim.

Submit exactly once with a single JSON field, for example `{"label":"P2"}` for an email. The value must exactly match one of the four strings in the system message's allowed-label list. Extra fields, duplicate fields and unlisted values are invalid. Direct20 renders one JSON object per historical submission, with `id`, `input`, `submitted` and `feedback.correct`. The input contains the complete email, order, file path or itinerary. All 20 submissions per instance are synthetic offline records. Skill extraction uses one public trajectory schema across all four environments. For CO, select the balanced suite with `--balanced`.

```sh
python -B -m email_classification_env --instance MX01 --case Q01 messages --condition direct20
python -B -m order_checkout_env messages --instance OD01 --case Q01 --condition given_rules
python -B tasks/boolean/code-review-routing/source/episode.py prompt CO01 Q01 --balanced --condition given_rules
python -B -m hotel_booking_env messages HT01 Q01 --condition given_rules
```

## Skill extraction

To stage a compact runtime on a worker, build the archive from the evaluation
revision with `python tasks/boolean/suite/package_runtime.py release.tar.gz --ref HEAD`.
Extract it into a fresh directory, run `python -m pip install -e .` there, and check the downstream imports with
`python -B -c "from skill_experiments import bge_top5, qwen_merge20"`.

Run from the release root. Every synthetic historical submission has an ID, an initial observation
with the public task, domain input and four options, and one step. The step holds the submitted
label in `action.label` and the environment's Boolean feedback in `observation.correct`. A false
value excludes only the submitted label for the observed input. All four balanced corpora store
these same three fields on disk: `id`, `initial_observation` and `steps`. The initial observation
contains `task`, `options` and the domain field (`email`, `order`, `path` or `trip`).
Direct20 derives its compact references from these stored trajectories.

The [MX01](../../../storage/balanced_mail_order_en_v1/mail/instances/MX01/training20/trajectories.jsonl),
[OD01](../../../storage/balanced_mail_order_en_v1/order/instances/OD01/training20/trajectories.jsonl) and
[CO01](../code-review-routing/source/data12_balanced/CO01/public/training20.jsonl) files contain one JSON record per line.
The [hotel reference file](../hotel-booking/source/historical_references.json) stores those records in each company's `history` array.

The [archived MX skill extraction inputs](skill-inputs/MX/) preserve the earlier prompts for all twelve email organizations. Use the commands below to render current prompts from the same training trajectories.

The following commands show the exact inputs for pooled Qwen, individual Qwen and Trace2Skill.
They also work with MX, OD, CO and HT instance IDs.

```sh
python -m skill_experiments.family_skills boolean CO01 trajectories
python -m skill_experiments.family_skills boolean HT01 messages --method qwen_one
python -m skill_experiments.family_skills boolean MX01 messages --method qwen_twenty --trace H01
python -m skill_experiments.family_skills boolean OD01 messages --method trace2skill --trace H01
```

Use the same release entry point for new extractions. Supply the experiment's existing configuration
with a configured extraction endpoint and a fresh output directory. For example:

```sh
python -m skill_experiments.family_skills boolean CO01 extract --method qwen_twenty --config /path/to/run-config.json --out /path/to/new-run
```

### Reuse the twenty new skills

For each instance, run `qwen_twenty` once in a fresh directory. Pass that same directory to
each downstream method. The commands below use CO01. Replace the instance and paths for MX, OD
or HT. Each output directory must be new.

```sh
python -m skill_experiments.family_skills boolean CO01 extract --method qwen_twenty --config run-config.json --out runs/CO01/seeds
python -m skill_experiments.family_skills boolean CO01 downstream --method all --seeds runs/CO01/seeds --config run-config.json --out runs/CO01/organized
```

The group command checks the collection once and writes separate `qwen_merge20`, `bge_top5` and
`skillpyramid` subdirectories. Its top-level `COMPLETE.json` records the shared collection hash
after all three finish. To run a single method, pass its name and a fresh method output directory.

The input check verifies H01 through H20 against the instance's current induction prompts, the
saved first model responses and the frozen combined skill. Its `SOURCE.json` records the same
twenty individual skill hashes. The merge makes one model call and saves a shared `SKILL.md`.
Top-five retrieval ranks the twenty texts for each question. It defaults to the existing
Qwen3 embedding model. Select `--encoder bge` for BGE-M3, `--weights PATH` for a local checkpoint,
or `--match situation` to rank the public training inputs and return their corresponding skills.
SkillPyramid builds a native BM25 pyramid from the twenty originals, then uses native two-stage
creation for each public question. Initialize the pinned `skill_pyramid` submodule or supply
its checkout with `--pyramid-root PATH`.

Top-five and SkillPyramid write `cases/<question>/TASK_SKILL.md`. All three methods write the
model-ready `cases/<question>/messages.json` for each of the twelve held-out questions and a
`COMPLETE.json` after all twelve are ready. These are inputs for a subsequent evaluation.
Trace2Skill and SkillRefiner continue to take the original trajectories as evidence.
