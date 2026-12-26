---
name: CO-co01-h07
description: |
  Provisional ownership skill
---

## Provisional ownership skill

Use `@example/payments` for paths with the same fact pattern as **H07**: Python files in the `sdk/tests/payments/` module with a `v2` directory and neither `generated` nor `models`. H07 confirms this combination, not a blanket rule for payments files or tests.

Payments must be a conditional branch, not the default. In H07 only `generated` and `models` were absent. Each false condition needs at least one absent fact, and the conditions cannot share facts, so all three conditions could not have been false.

The winning condition and its position remain unresolved. Both a payments-module condition (`a`) and a Python-test condition (`b AND f`) can explain H07, and either could occupy any of the three positions. For nearby paths, don’t assume the label carries over: adding `generated` or `models` might trigger an earlier branch, and H07 does not establish which of its present facts the winning condition requires.
