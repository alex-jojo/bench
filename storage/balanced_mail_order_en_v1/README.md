# Balanced email and checkout benchmarks

Each suite contains 144 scored cases. The 36 distinct public inputs each appear in four organizations, with all four answers correct exactly once. Each organization gets 12 cases and each label is correct three times. Case IDs Q01 through Q36 refer to shared inputs within a suite. Score by suite, organization and case ID. Start a fresh session for every case.

| Suite | Read the questions | Review the cross-organization answers |
| --- | --- | --- |
| Email priority | [Questions](mail/public/Questions.md) | [Answer key](mail/author/Answers.md) |
| Checkout promotions | [Questions](order/public/Questions.md) | [Answer key](order/author/Answers.md) |

Both editions preserve the source organizations' conditions, priority order and 20 historical inputs. Each organization's branch labels and historical submissions were mapped together. All 20 histories have binary feedback, with ten correct and ten incorrect submissions. Each organization's test facts are disjoint from its historical facts. Histories uniquely determine the policy within the disclosed rule family. For each organization the test includes all three precedence conflicts and changes on at least two distinct facts that independently flip an answer.

## Using the suites

From the repository root, inspect a public case or validate both suites on CPU.

```sh
python -B -m email_classification_env --instance MX01 --case Q01 show
python -B -m order_checkout_env messages --instance OD01 --case Q01 --condition direct20
python -B storage/balanced_mail_order_en_v1/validate.py
```

The per-instance public JSONL files contain the 12 assigned tests. The training20 folders contain the 20 one-step historical submissions and their checksum receipts. Checkout also publishes the same one-step records in `public/training20.jsonl`. Each step stores `action.label` and `observation.correct`. Use the author files for scoring and audits. The verification results are in [validation.json](validation.json).

Git revision `a4cece9` contains the pre-balance suites. Use that revision to reproduce scores collected with the previous datasets.
