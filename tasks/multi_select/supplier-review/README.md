# PR01: supplier admission through independent checks

**PR01** · [Training histories](../../../storage/parallel_review/datasets/pr01_twelve_native_ids_20261109_v1/data/instances/PR01/public/training/trajectories.jsonl) · [Held-out cases](../../../storage/parallel_review/datasets/pr01_twelve_native_ids_20261109_v1/data/instances/PR01/public/test/questions.jsonl) · [Protocol](../suite/README.md) · [Grader](source/suite.py) · [Native package](source/)

The maintained PR01–PR12 suite uses six checks and the interactive protocol. The single-organization and eight-check X/Y editions are separate historical datasets.

For the single-response [multi-select benchmark](../suite/README.md), run `python -m multi_select messages PR01 Q01 --protocol selection` from the repository root. The interactive environment below provides the original trajectories.

This is the A–F, twelve-organization version of the parallel review environment.
The environment retains the accepted A–F task, prompts and scoring, with native
short identifiers throughout. It uses Python 3.10+ and the standard library; model execution uses the
repository's existing `skill_experiments` pipeline and its dependencies.

## Task and interface

Each independent episode reviews one supplier application. Its five public
attributes are settlement region, payment channel, data access, onsite service,
and supplier tier. All six material handles are initially available. Checks are
read-only, independent, and may run in any order.

The model makes one JSON tool call per turn:

```json
{"tool":"inspect","arguments":{"application_id":"P1","check_id":"A"}}
```

`inspect` returns facts, a finding, and an episode-specific evidence ID.
`submit_report` ends the episode and supplies `checks` (each with `check_id`,
`finding`, and `evidence_id`) plus `decision`. Inspect all applicable materials,
report each applicable check exactly once, and use `request_changes` if any
applicable finding is defective; otherwise use `approve`. An inapplicable
material's defect does not change the decision. Checks X and Y are excluded.

The benchmark adapter explicitly sets a budget of 12 calls, including submission
and malformed calls. Use `PR01SuiteAdapter` through the shared pipeline for the
benchmark's per-organization policies and short IDs. It loads the frozen cases
and invokes the environment directly. The lower-level `Session` retains its
legacy default of six; the suite explicitly supplies twelve.

## Policies, feedback, and scoring

An instance is one fixed organization policy, not one question. A and B are
always required. The twelve policies combine three settlement variants
(overseas only, all regions, domestic only), two data variants (personal only,
anonymous or personal), and two onsite variants (all onsite service, onsite
service from premium suppliers). When settlement review applies, direct payment
requires C and platform payment requires D. Data review requires E; onsite review
requires F. These definitions and private fixtures belong to the backend, not
the learner's input.

Historical training records contain first-inspection process rewards and final
outcomes. First valid inspection of an applicable check earns one point even
when its material has a defect. Duplicate, inapplicable, or invalid inspections
earn zero. Current evaluation hides rewards, accumulated scores, required-set
information, and terminal correctness. Material validity and applicability are
separate.

`suite.py` implements `pr01_report_noextra_v3`: extra or duplicate report items
make the report partial score zero. Otherwise, the score is the fraction of
required checks that were actually inspected and reported with matching finding
and evidence. Strict success additionally requires a complete exact report and
the correct decision. Inspection coverage, report partial score, and strict
success remain separate metrics. Extra inspections alone do not fail a report.

Application, material, entity, supplier and certificate identifiers are stored
directly as short values in the dataset: `P1`, `M1`–`M6`, `U1`, `S1`, `C1`, etc.
The backend and model use the same values without aliases or conversion tables.
Each episode issues native evidence IDs `V1`, `V2`, etc. on the first successful
inspection of a check; repeated inspections reuse the same evidence ID. Reports
must match the current episode's actual observations. IDs reset between episodes.

## External benchmark data

The accepted dataset contains 12 instances, each with 20 complete training
episodes (10 successful and 10 unsuccessful) and 12 held-out questions. Each
training episode has a distinct five-attribute application profile and uses
4–7 calls including submission. Six failures omit one
required check, and four report an inspected but inapplicable check. Successful
episodes include five approvals and five correct requests for changes. Rebuild the training cases and public histories with `python -m parallel_review_env.training`.

The [native dataset](../../../storage/parallel_review/datasets/pr01_twelve_native_ids_20261109_v1/data/)
contains the public histories and the private case fixtures used to replay them.
Point `data` in a local configuration to a dataset with this structure.

```text
data/
  FEEDBACK_MODE.json        # {"mode":"hidden"}
  IDENTIFIERS.json          # {"identifier_format":"pr01_native_short_ids_v1"}
  instances/PR01/           # through PR12
    public/tools.json
    public/training/trajectories.jsonl
    public/test/questions.jsonl
    private/policy.json
    private/cases/Q01.json  # through Q12
    private/training_cases/T01.json  # through T20
    private/answers.json
```

Only the selected instance's public training records enter skill induction.
Private files remain available to the environment and scorer only. Held-out
questions must not enter induction. Do not mix histories or skills across
organizations. The dataset's uniqueness claim is limited to Boolean
applicability functions depending on at most two of the five public attributes
(292 distinct candidates per check); it does not guarantee model learnability.

Use the native-ID dataset with this source version. The adapter rejects datasets
without its `IDENTIFIERS.json` format marker; older long-ID datasets and frozen
experiment installations remain separate. The marker describes the data format
and contains no identifier mappings. A migrated dataset is stored on the server
at `storage/parallel_review/datasets/pr01_twelve_native_ids_20261109_v1/data`.

## Shared pipeline

The existing pipeline supports no context, given rules, direct experience,
one Qwen skill, twenty independent Qwen skills concatenated verbatim, and
Trace2Skill. `experiments/skill_experiments/configs/pr01_af_twelve.example.json` selects the
three most recent comparison conditions. Copy it to a local configuration and
set external data, tokenizer, output, and endpoint locations before running.

```bash
python -B -m skill_experiments prepare --config local-config.json
python -B -m skill_experiments run --config local-config.json
python -B -m skill_experiments audit --config local-config.json
```

`prepare` performs CPU preparation without model inference. `run` sends model
requests and requires explicitly configured endpoints. Use a fresh output
directory. Trace2Skill additionally requires its pinned upstream checkout.
Qwen skill induction uses a 16,384-token output cap and test calls use 8,192,
within a 32,768-token context window. Incomplete skills are preserved as failures;
there is no partial-skill fallback, manual correction, or automatic model retry.

The staged source excludes historical GPU launchers, service guards, deployment
receipts, earlier dataset builders, and tests that target the removed X/Y
interface. Frozen server installations and existing results are separate from
this source checkout.

## Design references

Material organization was informed by SkillsBench's `invoice-fraud-detection`,
and evidence-grounded reports by its `nda-playbook-review` task. The deterministic
materials, hidden applicability policies, process rewards, and tool protocol are
implemented for this environment; no original task data or scoring code is
copied.
