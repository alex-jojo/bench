# Boolean rule classification

In the `bool` family, the model reads one complete observation and submits one of four labels. Each instance defines six Boolean facts, three ordered conditions and a default label. The first true condition determines the label. If all three conditions are false, the instance uses its default.

| Environment | Input | Output | Balanced dataset |
| --- | --- | --- | --- |
| [MX · Email priority](../email_classification_env/README.md) | One email | Priority P0–P3 | [MX01–MX12](../storage/balanced_mail_order_en_v1/mail/instances/) |
| [OD · Checkout promotions](../order_checkout_env/README.md) | One order | Checkout promotion | [OD01–OD12](../storage/balanced_mail_order_en_v1/order/instances/) |
| [CO · Code review routing](../code_review_routing_pilot/README.md) | One changed file path | Owning team | [CO01–CO12](../code_review_routing_pilot/data12_balanced/) |
| [HT · Hotel booking](../hotel_booking_env/README.md) | One business trip | Contract hotel | [HT01–HT12](../hotel_booking_env/public/en/) |

For example, [store OD01](../storage/balanced_mail_order_en_v1/order/instances/OD01/author/policy.json) awards double points if the customer is a member and the order includes a store-brand item. If that rule matches, the decision is complete even when a later rule also matches.

Each environment has 12 instances, each with 20 historical submissions and 12 held-out cases. A successful historical submission confirms the submitted label. A failed submission rules out that label for the observation. The four environments contain 576 held-out instance–case pairs in total.

The [Qwen3-4B evaluation](evaluations/2026-11-23/README.md) includes the exact Direct and Given Rules prompts, per-case submissions and scores before and after the prompt clarifications. [Skill trajectory examples](examples/) show one historical submission from each environment.

## Native prompts and scoring

The direct, given-rules and direct20 conditions use the same six English sections for MX, OD, CO and HT. The system message contains Task Definition, Output Contract, Shared Public Task Structure and Feedback Semantics. The user message contains Reference Context and Initial Observation. Direct supplies no reference, given_rules supplies the current instance's ordered rules, and direct20 supplies all 20 historical submissions with feedback. Each condition presents the same current observation for a given case. When evaluating a learned skill, the system message uses the same task and answer contract. The user message contains the observation as JSON with a top-level `reference_context` object whose `kind` is `skill` and whose `content` is the skill text. The facts and allowed condition syntax are specific to the environment.

Submit exactly once with a single JSON field, for example `{"label":"P2"}` for an email. The value must exactly match one of the four strings in the current observation's options list. Extra fields, duplicate fields and unlisted values are invalid. Direct20 renders one JSON object per historical submission, with `id`, `input`, `submitted` and `feedback.correct`. The input contains the complete email, order, file path or itinerary. All 20 submissions per instance are synthetic offline records. Skill extraction uses one public trajectory schema across all four environments. For CO, select the balanced suite with `--balanced`.

```sh
python -B -m email_classification_env --instance MX01 --case Q01 messages --condition direct20
python -B -m order_checkout_env messages --instance OD01 --case Q01 --condition given_rules
python -B code_review_routing_pilot/episode.py prompt CO01 Q01 --balanced --condition given_rules
python -B -m hotel_booking_env messages HT01 Q01 --condition given_rules
```

## Skill extraction

To stage a compact runtime on a worker, build the archive from the evaluation
revision with `python bool/package_runtime.py release.tar.gz --ref HEAD`.
Extract it into a fresh directory and check the downstream imports there with
`python -B -c "from skill_experiments import bge_top5, qwen_merge20"`.

Run from the release root. Every synthetic historical submission has an ID, an initial observation
with the public task, domain input and four options, and one step. The step holds the submitted
label in `action.label` and the environment's Boolean feedback in `observation.correct`. A false
value excludes only the submitted label for the observed input. All four balanced corpora store
these same three fields on disk: `id`, `initial_observation` and `steps`. The initial observation
contains `task`, `options` and the domain field (`email`, `order`, `path` or `trip`).
Direct20 derives its compact references from these stored trajectories.

The [MX01](../storage/balanced_mail_order_en_v1/mail/instances/MX01/training20/trajectories.jsonl),
[OD01](../storage/balanced_mail_order_en_v1/order/instances/OD01/training20/trajectories.jsonl) and
[CO01](../code_review_routing_pilot/data12_balanced/CO01/public/training20.jsonl) files contain one JSON record per line.
The [hotel reference file](../hotel_booking_env/historical_references.json) stores those records in each company's `history` array.

The [MX skill extraction inputs](skill-inputs/MX/) contain the exact English messages for all 12 email organizations. Each JSONL file has one pooled Qwen input, 20 individual Qwen inputs and 20 Trace2Skill inputs. The system message distinguishes an explicit completion deadline from an explicit request for urgent or immediate action. Each record identifies its method and the historical submission IDs it uses.

The following commands show the exact inputs for pooled Qwen, individual Qwen and Trace2Skill.
They also work with MX, OD, CO and HT instance IDs.

```sh
python -m skill_experiments.bool_skills CO01 trajectories
python -m skill_experiments.bool_skills HT01 messages --method qwen_one
python -m skill_experiments.bool_skills MX01 messages --method qwen_twenty --trace H01
python -m skill_experiments.bool_skills OD01 messages --method trace2skill --trace H01
```

Use the same release entry point for new extractions. Supply the experiment's existing configuration
with a configured extraction endpoint and a fresh output directory. For example:

```sh
python -m skill_experiments.bool_skills CO01 extract --method qwen_twenty --config /path/to/run-config.json --out /path/to/new-run
```

### Reuse the twenty new skills

For each instance, run `qwen_twenty` once in a fresh directory. Pass that same directory to
each downstream method. The commands below use CO01. Replace the instance and paths for MX, OD
or HT. Each output directory must be new.

```sh
python -m skill_experiments.bool_skills CO01 extract --method qwen_twenty --config run-config.json --out runs/CO01/seeds
python -m skill_experiments.bool_skills CO01 downstream --method all --seeds runs/CO01/seeds --config run-config.json --out runs/CO01/organized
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
