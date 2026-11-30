# Onboarding letters for twelve companies

**OL01** · [Training histories](../../../onboarding_letter_env/data/OL01/public/training/trajectories.jsonl) · [Held-out cases](../../../onboarding_letter_env/data/OL01/public/test/questions.jsonl) · [Protocol](../../../multi_select/README.md) · [Grader](../../../onboarding_letter_env/core.py) · [Native package](../../../onboarding_letter_env/)

For the single-response [multi-select benchmark](../../../multi_select/README.md), run `python -m multi_select messages OL01 Q01` from the repository root. The interactive environment below provides the original trajectories.

The agent prepares an English onboarding letter for one of twelve companies (OL01 through OL12). A work order contains five independent flags and a reference sheet for all eight section templates. Each valid write appends one section using named string fields. Submission renders the document. Each episode starts with an empty draft and allows twelve calls, including submission. Histories are scripted and labeled with the final outcome.

Each company directory contains public test cases and histories and a private policy and field-level answer key. All twelve companies receive identical test work orders. Each company has ten separate training orders, with one successful and one failed trajectory each. All companies require appointment and contact details. None uses the referral or anniversary sections.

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
python -B -m onboarding_letter_env.run_pair --url http://127.0.0.1:8000 --output runs/ol01 --workers 6
python -B -m onboarding_letter_env.run_pair --score --output runs/ol01
python -B -m onboarding_letter_env.run_pair --company OL02 --url http://127.0.0.1:8000 --output runs/ol02 --workers 6
python -B -m onboarding_letter_env.run_pair --company OL02 --score --output runs/ol02
```

The score command checks each saved request and observation on replay and fills in missing process scores in older case JSONL files. Each scored turn records `reward` and cumulative `points` beside the public `event`. RESULTS.json contains the submitted letters, process totals and terminal grades. Restart an interrupted run using the same output directory and settings after its previous runner exits.
