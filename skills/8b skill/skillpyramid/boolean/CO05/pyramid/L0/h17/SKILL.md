---
name: CO-co05-h17
description: |
  The observation establishes that paths starting with `sdk/tests/` (condition b) map to `@example/quality`. This is confirmed by the incorrect submission of `@example/core` for the path `sdk/tests/payments/v1/generated/models/refund.test.ts`, which clearly satisfies condition b.
---

The observation establishes that paths starting with `sdk/tests/` (condition b) map to `@example/quality`. This is confirmed by the incorrect submission of `@example/core` for the path `sdk/tests/payments/v1/generated/models/refund.test.ts`, which clearly satisfies condition b. 

**Skill**: If a path starts with `sdk/tests/`, the team is `@example/quality`.  
**Unresolved Alternative**: Could there be a scenario where a path meets multiple conditions (e.g., `sdk/tests/` and `generated`)? The current evidence rules out this possibility for the given instance, as no overlapping conditions were triggered.
