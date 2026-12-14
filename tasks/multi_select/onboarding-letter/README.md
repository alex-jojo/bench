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

Each company uses the same twelve held-out profiles and the remaining twenty profiles once each for training. Ten scripted training letters succeed and ten fail, each in four to eight calls including submission. Failed letters omit a required section or add one to four unnecessary sections. The generator shuffles the addition order and never repeats a section. The seed is 15000 plus the company number.

Each historical step has an integer `observation.reward`. The first accepted addition of each required section earns 1. An unnecessary section, duplicate, invalid call or submission earns 0. Live observations hide step scores by default. A successful draft also labels every absent section as unnecessary for that profile. The verifier checks that these combined observations identify a single rule per section among the 112 Boolean functions of at most two attributes. Individual actions need not have both positive and negative examples.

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

From the repository root with the project installed, regenerate the policy files, keys and histories, verify the suite or preview a compact work order.

```sh
python -B -m onboarding_letter_env.fixtures
python -B -m onboarding_letter_env.verify
python -B -m multi_select messages OL01 Q01
python -B -m multi_select messages OL01 Q01 --condition given_rules
```
