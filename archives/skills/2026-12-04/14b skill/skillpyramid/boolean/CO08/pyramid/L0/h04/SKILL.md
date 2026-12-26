---
name: CO-co08-h04
description: |
  Skill for Future Cases
---

### Skill for Future Cases

**Provisional Rule:**  
If the path contains a directory immediately after `sdk/src/` or `sdk/tests/` named **exactly** `payments`, assign the label `@example/payments`.  

**Supporting Evidence:**  
- Trajectory **H04** confirms this rule: the path `sdk/tests/payments/v1/custom/codecs/refund_codec.test.ts` meets the condition (directory after `sdk/tests/` is `payments`), and the label `@example/payments` was correct.  

**Unresolved Alternatives:**  
- The presence of `v1` (condition d) or other subdirectories does not override this rule, as the first-matched condition (a) takes precedence.  
- Other conditions (e.g., `generated`, `models`, or `.py` files) are not tested here and may apply to different cases.  

**Instance-Specific Guidance:**  
Prioritize checking for `payments` as the immediate subdirectory of `sdk/src/` or `sdk/tests/`. This is the strongest signal for the `@example/payments` team.
