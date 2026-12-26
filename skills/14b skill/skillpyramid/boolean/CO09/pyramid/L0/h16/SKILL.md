---
name: CO-co09-h16
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
If the path starts with `sdk/src/payments` or `sdk/tests/payments`, assign to `@example/payments`. The presence of `generated`, `v2`, or `models` in deeper directories does not override this, as condition **a** (immediate `payments` directory after `sdk/src/` or `sdk/tests/`) is evaluated first.  

**Evidence:**  
- Trajectory H16: Path `sdk/src/payments/v2/generated/codecs/refund_codec.ts` triggered condition **a** (immediate `payments` directory after `sdk/src/`), leading to correct label `@example/payments`.  

**Unresolved Alternatives:**  
- Could other conditions (e.g., `generated` or `models`) ever override **a**? Not in this instance, but further examples would clarify.  
- Does the filename extension (e.g., `.ts`) influence the decision? No, as condition **f** (`.py` files) is unrelated here.
