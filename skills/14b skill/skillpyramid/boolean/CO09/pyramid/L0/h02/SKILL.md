---
name: CO-co09-h02
description: |
  Provisional Skill for Team Assignment
---

### Provisional Skill for Team Assignment

**Observation:**  
If the file path starts with `sdk/tests/payments/`, the team is **`@example/core`**. This is supported by **trajectory H02**, where the path `sdk/tests/payments/v1/custom/codecs/refund_codec.test.ts` was correctly labeled as `@example/core`.

**Unresolved Alternatives:**  
- Other paths in `sdk/src/payments/` or `sdk/tests/payments/` may fall under different teams (e.g., `@example/payments`), but no evidence rules this out.  
- The presence of `v1`, `codecs`, or `test` in the path does not override the team assignment in this case.  

**Instance-Specific Guidance:**  
Prioritize the first condition that matches the path structure. For paths starting with `sdk/tests/payments/`, assign to `@example/core`. If no condition matches, default to `@example/quality` or `@example/sdk-tooling` based on other directory components (`generated`, `v2`, `models`).
