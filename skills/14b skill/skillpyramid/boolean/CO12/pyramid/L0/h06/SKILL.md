---
name: CO-co12-h06
description: |
  Provisional Skill
---

### Provisional Skill

**Observation:** When the path starts with `sdk/src/payments` or `sdk/tests/payments`, the team is `@example/quality`. This is supported by trajectory **H06**, where the path `sdk/src/payments/v1/custom/codecs/refund_codec.py` was correctly labeled as `@example/quality`.

**Unresolved Alternatives:**  
- The mapping between `payments` directory and `@example/quality` may not be universal; other paths under `payments` might fall under different teams.  
- The presence of `.py` (condition f) or other directory components (e.g., `v1`, `custom`) could influence the label but were not tested in this case.  

**Instance-Specific Guidance:**  
- Prioritize the `payments` directory in `sdk/src/` or `sdk/tests/` as a strong indicator for `@example/quality`.  
- If the path includes `generated`, `v2`, or `models` (conditions c, d, e), defer to `@example/sdk-tooling`.  
- Default to `@example/core` if none of the above apply.  

**Example:**  
- `sdk/src/payments/...` → `@example/quality`  
- `sdk/tests/payments/...` → `@example/quality`  
- `sdk/src/generated/...` → `@example/sdk-tooling`  
- `sdk/src/core/...` → `@example/core`
