---
name: CO-co04-h11
description: |
  **Skill:**
---

**Skill:**  
If a file path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign it to `@example/payments`. This overrides other conditions (e.g., `v1`, `custom`, or non-`.py` files).  

**Observations from H11:**  
- Path `sdk/src/payments/v1/custom/codecs/refund_codec.ts` satisfies condition **a** (immediate `payments` directory after `sdk/src/`).  
- The incorrect submission `@example/core` ignored this rule, highlighting the need to prioritize condition **a** when `payments` is the direct subdirectory of `sdk/src/` or `sdk/tests/`.  

**Unresolved Alternatives:**  
- No evidence yet confirms whether `v1` or `custom` directories affect team ownership.  
- The role of `.ts` files in team assignment remains untested (condition **f** is not triggered here).  

**Future Guidance:**  
Always check if `payments` is the immediate subdirectory of `sdk/src/` or `sdk/tests/` first. If true, assign to `@example/payments`. Only consider other conditions (e.g., `generated`, `models`, `v2`) if **a** and **b** are false.
