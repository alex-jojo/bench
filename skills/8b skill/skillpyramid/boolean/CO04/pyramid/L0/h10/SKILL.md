---
name: CO-co04-h10
description: |
  The observations establish that when a path starts with `sdk/tests/payments/` (satisfying condition a), the team is consistently labeled as `@example/payments`. This is confirmed by the correct feedback for the example path `sdk/tests/payments/v1/custom/models/test_refund.py`.
---

The observations establish that when a path starts with `sdk/tests/payments/` (satisfying condition a), the team is consistently labeled as `@example/payments`. This is confirmed by the correct feedback for the example path `sdk/tests/payments/v1/custom/models/test_refund.py`. 

**Skill**: If the path begins with `sdk/tests/payments/` (i.e., the directory immediately after `sdk/tests/` is `payments`), the team is `@example/payments`. This rules out other teams for such paths. 

**Unresolved Alternative**: Paths starting with `sdk/tests/` but not meeting condition a (e.g., `sdk/tests/otherdir/...`) might still fall under `@example/quality` or another team, but this requires further observations. 

**Guidance**: Prioritize condition a over condition b (path starting with `sdk/tests/`) when evaluating ownership.
