---
name: CO-co07-h11
description: |
  Skill for Future Cases with Payments Priority
---

### Skill for Future Cases with Payments Priority

**Provisional Rule:**  
If a file path contains both the `generated` and `v2` directories (regardless of depth), the owning team is **`@example/core`**. However, paths starting with `sdk/src/payments/` or `sdk/tests/payments/` override this rule via a reusable atomic capability.

**Observation from H11:**  
The path `sdk/tests/payments/v2/generated/codecs/refund_codec.test.ts` now maps to `@example/payments` through the reusable `sdk-path-to-payments-team` skill, which unconditionally identifies payments module paths. This confirms the updated priority rule using shared logic.

**Unresolved Alternatives:**  
- Other combinations of `generated`, `v2`, or `models` (e.g., `@example/sdk-tooling` or `@example/quality`) may still apply, but no evidence exists to confirm or rule these out.  
- The presence of `payments` (a) or `sdk/tests` (b) now takes precedence over `generated`/`v2` in determining team ownership through the shared atomic rule.

**Instance-Specific Guidance:**  
1. [reuse skill: sdk-path-to-payments-team | when: path starts with sdk/src/payments/ or sdk/tests/payments/ | provides: @example/payments]  
2. If the above returns no team, check for both `generated` and `v2` directories to assign `@example/core`.  
3. Prioritize the payments condition over other directory components when determining team ownership.
