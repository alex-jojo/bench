---
name: CO-co02-h13
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign `@example/payments` (condition **a**). This overrides other conditions like **f** (`.py` files) or defaults.  

**Observations from Trajectory H13:**  
- The path `sdk/src/payments/v1/custom/codecs/refund_codec.py` satisfies **a** (immediate `payments` directory after `sdk/src/`).  
- The incorrect submission `@example/core` was ruled out by feedback, confirming **a** takes precedence.  

**Unresolved Alternatives:**  
- No evidence yet rules out other conditions (e.g., `generated`, `v2`, or `models` directories) in deeper paths.  
- `@example/core` might apply to files outside `payments` directories, but this case explicitly triggers **a**.  

**Future Guidance:**  
Prioritize **a** for paths under `sdk/src/payments/` or `sdk/tests/payments/`. Only consider other conditions if **a** is false.
