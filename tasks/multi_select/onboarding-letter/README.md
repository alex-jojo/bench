# Onboarding letters for twelve companies

**OL01** · [Training histories](source/data/OL01/public/training/trajectories.jsonl) · [Held-out cases](source/data/OL01/public/test/questions.jsonl) · [Protocol](../suite/README.md) · [Grader](source/core.py) · [Native package](source/)

For the single-response [multi-select benchmark](../suite/README.md), run `python -m multi_select messages OL01 Q01 --protocol selection` from the repository root. The interactive environment below provides the original trajectories.

The agent prepares an English onboarding letter for one of twelve companies (OL01 through OL12). A work order contains five independent flags and a reference sheet for all eight section templates. Each valid write appends one section using named string fields. Submission renders the document. Each episode starts with an empty draft and allows twelve calls, including submission. Histories are scripted and labeled with the final outcome.

Each company directory contains public test cases and histories and a private policy and field-level answer key. All twelve companies receive identical test work orders. Each company uses the twenty remaining profiles once each. Ten training letters succeed and ten fail, each in four to eight calls including submission. On profiles requiring only two sections, a failed letter probes additional sections with correct field values. The first-write rewards reveal which of the attempted sections apply. All companies require appointment and contact details. None uses the referral or anniversary sections.

Each historical step has an integer `observation.reward`. The first appended copy of a required section earns 1 when every field matches the work order. A wrong first copy, duplicate, optional section, invalid call or submission earns 0. A rejected call appends nothing and leaves the section available for credit. The final outcome grades the complete letter. Live observations hide step scores.

Each adjacent pair differs in the inclusion rule for one section. The table lists all test orders that distinguish the two companies. The rest of each company's policy is in its private policy file.

| Companies | Section | First company's condition | Second company's condition | Distinguishing orders |
| --- | --- | --- | --- | --- |
| OL01 / OL02 | Training schedule | Cohort training | Cohort training and remote work | Q02, Q04, Q10 |
| OL03 / OL04 | Equipment handover | Company equipment | Company equipment and remote work | Q03, Q04 |
| OL05 / OL06 | Relocation support | Cross-city move and support request | Cross-city move or support request | Q07, Q08, Q11 |
| OL07 / OL08 | Remote access | Remote work | Remote work or cohort training | Q02, Q04, Q10 |
| OL09 / OL10 | Training schedule | Cohort training | Cohort training without company equipment | Q04, Q12 |
| OL11 / OL12 | Relocation support | Cross-city move | Support request | Q07, Q08, Q11 |

The direct and given-rules conditions use the same work orders, interface, single-step instructions and per-turn seeds. The latter adds the complete company policy. Neither baseline sees training histories.

Exact success requires one copy of every applicable section with all values correct and a valid submission. Selection accuracy ignores value errors. Without extras or duplicates, a submitted letter receives one unit of partial credit per fully correct required section divided by the number required. An extra section, a duplicate or a missing submission earns zero.

Run from the workspace root:

```sh
python -B -m onboarding_letter_env.verify
python -m skill_experiments eval multi_select OL01 direct --out runs/ol01/direct
python -m skill_experiments eval multi_select OL01 given_rules --out runs/ol01/rules
```
