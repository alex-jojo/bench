# Hotel booking

**HT01** · [Training histories](../../../hotel_booking_env/historical_references.json) · [Held-out cases](../../../hotel_booking_env/public/en/HT01/test12.jsonl) · [Protocol](../../../skill_experiments/bool_protocol.py) · [Grader](../../../hotel_booking_env/__init__.py) · [Native package](../../../hotel_booking_env/)

The shared history file is keyed by company ID. Select the same company for training and evaluation.

Read a business trip itinerary and choose the contract hotel required by the current company's travel policy. All four hotels are available and within budget. Each company uses three rules in priority order. The first matching rule selects the hotel. A default hotel applies if all three rules fail.

The English test set has 12 companies (HT01–HT12) and 12 independent cases per company, for 144 decisions. Each of the 36 distinct itineraries appears under four companies, with a different correct hotel at each company. Case IDs are local to each company. The evaluation also has 20 historical trips per company for the direct20 condition.

## Run one case

From the repository root, print the system and user messages for a case. To score a model response, pass its raw JSON on standard input.

```sh
python -B -m hotel_booking_env messages HT01 Q01
python -B -m hotel_booking_env messages HT01 Q01 --condition given_rules
echo '{"label":"Songting Hotel"}' | python -B -m hotel_booking_env score HT01 Q01
```

The response must contain a single `label` field with an exact option name. The grader reports `valid` for a well-formed choice and `task_success` for a correct choice.

## Data

- [English question booklet](../../../hotel_booking_env/public/en/Questions.md) and [per-company JSONL files](../../../hotel_booking_env/public/en). Section 5 of the user message holds the reference. Section 6 contains the current task, trip and four hotel options. The [native evaluation prompt](../../../hotel_booking_env/__init__.py) uses the [original company references](../../../hotel_booking_env/historical_references.json) for `given_rules` and `direct20`. The [public task description](../../../hotel_booking_env/public/en/system.txt) documents the rule family.
- [Answer key](../../../hotel_booking_env/author/answer_key.jsonl), [company policies](../../../hotel_booking_env/author/policy_design.json), [worked answers](../../../hotel_booking_env/author/Answers.md) and [coverage checks](../../../hotel_booking_env/author/checks.json). These files are for grading and analysis. Match answers by company and case ID.
