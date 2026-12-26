---
name: CO-co04-h09
description: |
  Provisional Skill for Path-to-Team Mapping
---

### Provisional Skill for Path-to-Team Mapping

**Rule:**  
If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign `@example/payments`. This takes precedence over other conditions.  

**Supporting Evidence:**  
- Trajectory **H09** confirms that `sdk/tests/payments/v2/generated/codecs/test_refund_codec.py` maps to `@example/payments` because the directory immediately after `sdk/tests/` is `payments` (satisfies **a**).  

**Unresolved Alternatives:**  
- Other paths not starting with `payments` (e.g., `sdk/src/core/`, `sdk/tests/models/`) may require checking subsequent conditions (e.g., **b**, **c**, **d**, **e**, **f**) or defaulting to `@example/core`.  
- The presence of `generated`, `v2`, or `models` in the path (e.g., `sdk/tests/generated/models/file.py`) does not override **a** if **a** is true.  

**Future Guidance:**  
Always prioritize **a** (payment module check) first. If **a** fails, evaluate **b** (test suite check) or other conditions in order.
