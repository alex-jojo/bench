---
name: CO-co05-h17
description: |
  The observation establishes that paths starting with `sdk/tests/` (condition b) map to the `@example/quality` team. This is confirmed by the incorrect feedback for `@example/core`, which rules out that label. The presence of `generated` or `models` directories (conditions c, e) does not override condition b since it is evaluated first.
---

The observation establishes that paths starting with `sdk/tests/` (condition b) map to the `@example/quality` team. This is confirmed by the incorrect feedback for `@example/core`, which rules out that label. The presence of `generated` or `models` directories (conditions c, e) does not override condition b since it is evaluated first. 

**Skill**: If a path begins with `sdk/tests/`, the team is `@example/quality`. This is supported by trajectory H17, where the path `sdk/tests/payments/v1/generated/models/refund.test.ts` was incorrectly labeled as `@example/core`, confirming the correct label is `@example/quality`. 

**Unresolved Alternative**: Could there be cases where `sdk/tests/` paths fall under another team? The rules do not specify, but the current evidence only confirms `@example/quality` for condition b.
