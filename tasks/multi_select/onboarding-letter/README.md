# Onboarding letters v3 for twelve companies

**OL01** · [Training histories](source/data/OL01/public/training/trajectories.jsonl) · [Held-out cases](source/data/OL01/public/test/questions.jsonl) · [Protocol](../suite/README.md) · [Grader](source/core.py) · [Native package](source/)

The agent builds a welcome letter using eight section IDs and five employee facts. Each company has its own policy. The appointment is the only universal section. Every other section can be required or excluded. The work orders, catalog, scoring and training split are unchanged from the previous ID-only edition. Use the matching edition of the policy, training histories, answer keys and learned skills together.

With hidden feedback, Qwen3-4B defaults to the original work order and expanded draft for every method. The explicit flags `--protocol interactive --legal-actions --ol-v1-id-only` select the same defaults. The policy comes from the current instance. The [single-response protocol](../suite/README.md) accepts a set of IDs.

Use one call per turn. For example, an agent may add section f on one turn and submit on a later turn.

```json
{"tool":"add_section","arguments":{"section":"f"}}
```

```json
{"tool":"submit","arguments":{}}
```

The observation contains `ok`, the ordered draft, `status` and `calls_left`. The original work-order view expands each ID with its mail-merge fields. The compact view shows the IDs alone. Rejected actions leave the draft unchanged. The twelve-call budget includes rejected calls and submission. Constrained decoding offers all eight IDs and submission on every turn, including unnecessary and previously selected sections.

## Training records

Each company has 20 scripted records in [trajectories.jsonl](source/data/OL01/public/training/trajectories.jsonl). Ten succeed and ten fail. Each uses a different employee profile and takes four to eight calls including the final submission. The other twelve profiles are held out. Two failed letters omit one required section each. Eight include one to four extra sections each. The [shared design](../README.md#exploratory-failures-in-mr-and-ol) supplies 16 explicit negative examples per company, with at least two distinct employee profiles for each of the seven conditional sections.

Each line uses `ol_structured_history_v1`. The `initial` object contains the original English request under `request`, an empty `draft`, `calls_left` and `status`. The learner reads the five facts from the request. The section catalog appears once in the learning context. Live interactions still show the full mail-merge sheet and expanded draft when using the ID-only interface.

Each step records the action, the ID draft, the immediate `observation.reward` and cumulative `points`. A required section earns one point on its first accepted addition. Extra sections, duplicates, rejected calls and submission earn zero. The `outcome` object records `process_points` and `task_success`. A letter with all required sections and one or more extra sections receives all process points and fails the final grade.

Direct20 and skill induction use the structured records. Direct and Given Rules receive no demonstrations. The [archived conversations](source/data/OL01/public/training/chat_history_v1.jsonl) preserve the original system message, mail-merge table, actions and expanded drafts. The [public ZIP exporter](source/export.py) includes both views and per-turn replays. Use revision `9c8c8b6e` to reproduce chat-based training. Regenerate buckets and skills when changing history formats.

### Rule recovery

The generator chooses successful profiles that distinguish each true section rule from every other Boolean function of at most two employee facts. The [standalone recovery program](source/recover.py) reads the English work orders, submitted actions and success labels. It needs no author files or step scores. For every company the ten successful records alone identify a unique truth table for each section among 112 candidates. The verifier also checks the step rewards, both reward values for every conditional ID, the complete 32-profile truth tables and all twelve held-out answer keys.

Run from the repository root to print the eight recovered truth tables for OL01.

```sh
python tasks/multi_select/onboarding-letter/source/recover.py tasks/multi_select/onboarding-letter/source/data/OL01/public/training/trajectories.jsonl
```

## Differences between companies

Each adjacent pair changes one inclusion condition. Every pair of companies differs on at least three held-out orders. The verifier compares sets of IDs, ignoring insertion order. These checks use the same twelve work orders for every company.

| Companies | Section that changes | Orders with different answers |
| --- | --- | --- |
| OL01 / OL02 | c · Training schedule | Q05, Q06, Q11, Q12 |
| OL03 / OL04 | d · Equipment handover | Q05, Q06, Q11, Q12 |
| OL05 / OL06 | e · Relocation support | Q07, Q08, Q11 |
| OL07 / OL08 | f · Remote access | Q03, Q04, Q05, Q06 |
| OL09 / OL10 | c · Training schedule | Q06, Q07, Q09 |
| OL11 / OL12 | e · Relocation support | Q07, Q08, Q11 |

For example, OL01 requires a training schedule when the employee usually works remotely or skips cohort training. OL02 requires it only when the employee skips training and usually works on site. A remote employee attending training therefore needs the schedule at OL01 and omits it at OL02.

The verifier also checks a fixed heuristic that includes the appointment and contact, follows the corresponding employee facts for training, equipment, relocation and remote access, and skips referral and anniversary benefits. It tries four relocation triggers (move, request, either, both). Every held-out answer differs from each heuristic on at least three sections. Reversing all seven conditional decisions also fails to recover any full answer. These are deterministic fixture checks.

The `direct` and `given_rules` conditions use the same work orders, interface, single-step instructions and per-turn seeds. Neither baseline sees training histories. Only `given_rules` appends the company's [section policy](source/data/OL01/private/policy.txt) after the work order. It applies to every work order for that company and contains no case answers.

Interactive prompts explain historical step rewards and final grading. This explanation includes no training examples or live scores. Only `direct20` supplies historical attempts during execution. Single-response prompts include the history guide only with those attempts. Skill creation retains the original training guide.

The [policy generator](source/policies.py) renders one rule per section in the [shared format](../suite/given_rules.py). For example, working on site corresponds to `normally_remote=false`. The [verifier](source/verify.py) checks the rendered rules against the company predicates on all 32 possible profiles.

Exact success requires a valid submission with exactly one copy of every applicable section, in any order. Partial credit is the fraction of required sections present. An extra section, a duplicate or a missing submission gives zero partial credit.

From the repository root with the project installed, regenerate both training views, verify the suite or preview a compact work order. Omit `--training-only` to regenerate the policies and keys as well.

```sh
python -B -m onboarding_letter_env.fixtures --training-only
python -B -m onboarding_letter_env.verify
python -B -m onboarding_letter_env.export OL-training.zip
python -B -m multi_select messages OL01 Q01
python -B -m multi_select messages OL01 Q01 --condition given_rules
```
