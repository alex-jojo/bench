# Onboarding letters v3 for twelve companies

**OL01** · [Training histories](source/data/OL01/public/training/trajectories.jsonl) · [Held-out cases](source/data/OL01/public/test/questions.jsonl) · [Protocol](../suite/README.md) · [Grader](source/core.py) · [Native package](source/)

The agent builds a welcome letter using eight section IDs and five employee facts. Each company has its own policy. The appointment is the only universal section. Every other section can be required or excluded. The work orders, catalog, scoring and training split are unchanged from the previous ID-only edition. Use the matching edition of the policy, training histories, answer keys and learned skills together.

New interactive evaluations use the original work order and expanded draft with `--protocol interactive --legal-actions --ol-v1-id-only`. The v1 flag selects the presentation and action interface. The policy comes from the current instance. The [single-response protocol](../suite/README.md) accepts a set of IDs.

Use one call per turn. For example, an agent may add section f on one turn and submit on a later turn.

```json
{"tool":"add_section","arguments":{"section":"f"}}
```

```json
{"tool":"submit","arguments":{}}
```

The observation contains `ok`, the ordered draft, `status` and `calls_left`. The original work-order view expands each ID with its mail-merge fields. The compact view shows the IDs alone. Rejected actions leave the draft unchanged. The twelve-call budget includes rejected calls and submission. Constrained decoding offers all eight IDs and submission on every turn, including unnecessary and previously selected sections.

## Training conversations

Each company has 20 scripted conversations in [trajectories.jsonl](source/data/OL01/public/training/trajectories.jsonl). Ten succeed and ten fail. Each uses a different employee profile and takes four to eight calls including the final submission. The other twelve profiles are held out. The ten failures include seven extra-section errors, one for each conditional ID, and three omissions. Each failed letter differs from its target by one ID.

Each record contains the original system message, the English request and mail-merge table, one assistant JSON call per turn and the expanded draft returned after each addition. The messages stop at the final assistant submission. The [same renderer](source/transcript.py) builds the expanded live interface and the scripted conversations. Every script starts with the appointment. Two per company vary the order of later additions. The random seed is 15000 plus the company number.

Scores are separate from the live conversation. In the evaluator log, `steps[].observation` stores the ID draft and `reward`. Each required ID earns 1 on its first accepted addition. Unnecessary IDs, duplicates, rejected calls and submission earn 0. `steps[].points` accumulates this credit and `process_points` is the total. `task_success` grades the exact submitted draft separately. A failure may retain all its process points after adding one unnecessary section.

Interactive induction and Direct20 use the original message roles and append `step_scores`, the terminal event, `process_points` and `task_success` after each completed demonstration. Only the user request and subsequent messages repeat across histories. Neither the company policy nor pre-extracted employee flags appear in the demonstrations. Interactive Direct and Given Rules receive no demonstrations.

The [public ZIP exporter](source/export.py) also provides one JSONL file per replay. Each line carries the exact request message prefix, the scripted JSON action in `response.choices[0].text`, the evaluator event, reward and points. `RESULTS.json` records the terminal labels. These files contain no model-generated reasoning, private policies, answer keys or held-out cases.

### Rule recovery

The generator chooses successful profiles that distinguish each true section rule from every other Boolean function of at most two employee facts. The [standalone recovery program](source/recover.py) reads the English work orders, submitted actions and success labels. It needs no author files or step scores. For every company the ten successful conversations alone identify a unique truth table for each section among 112 candidates. The verifier also checks the step rewards, both reward values for every conditional ID, the complete 32-profile truth tables and all twelve held-out answer keys.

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

The [policy generator](source/policies.py) pairs each predicate with its English condition. The [verifier](source/verify.py) checks the English rules against the company predicates on all 32 possible profiles.

Exact success requires a valid submission with exactly one copy of every applicable section, in any order. Partial credit is the fraction of required sections present. An extra section, a duplicate or a missing submission gives zero partial credit.

From the repository root with the project installed, regenerate the training conversations, verify the suite or preview a compact work order. Omit `--training-only` to regenerate the policies and keys as well.

```sh
python -B -m onboarding_letter_env.fixtures --training-only
python -B -m onboarding_letter_env.verify
python -B -m onboarding_letter_env.export OL-training.zip
python -B -m multi_select messages OL01 Q01
python -B -m multi_select messages OL01 Q01 --condition given_rules
```
