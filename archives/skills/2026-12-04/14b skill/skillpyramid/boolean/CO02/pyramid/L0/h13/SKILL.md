---
name: CO-co02-h13
description: |
  Provisional Skill for Path-to-Team Mapping
---

### Provisional Skill for Path-to-Team Mapping

**Observation:**  
When a path starts with `sdk/src/payments/` (e.g., `sdk/src/payments/v1/custom/codecs/refund_codec.py`), **condition a** is satisfied. This directly maps to the `@example/payments` team, regardless of deeper directory components or filename extensions (like `.py` in condition f).  

**Key Evidence:**  
- Trajectory **H13** confirms that paths under `sdk/src/payments/` **must** map to `@example/payments`, not `@example/core` or other teams.  
- Condition a takes precedence over conditions f (`.py` files) or others.  

**Unresolved Alternatives:**  
- No evidence yet rules out edge cases where `payments` appears deeper in the path (e.g., `sdk/src/other/payments/...`). However, the current rule explicitly requires `payments` to be the immediate subdirectory of `sdk/src/` or `sdk/tests/`.  

**Future Guidance:**  
Always prioritize **condition a** when `payments` is the immediate subdirectory of `sdk/src/` or `sdk/tests/`. Use `@example/payments` for such paths.
