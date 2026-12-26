---
name: CO-co02-h09
description: |
  Provisional Skill for Path-to-Team Mapping
---

### Provisional Skill for Path-to-Team Mapping

**Observations from Trajectory H09:**
- Path: `sdk/src/payments/v2/generated/models/refund.py`
- Submitted label: `@example/core` (incorrect)
- Correct label: `@example/payments` (based on rule **a** and **f**)

**Key Rules Established:**
1. **If the path starts with `sdk/src/payments/` (satisfies **a**) and the filename ends with `.py` (**f**), assign to `@example/payments`.  
   - Example: `sdk/src/payments/v2/generated/models/refund.py` → `@example/payments` (correct label).

2. **If any directory component is `generated`, `v2`, or `models` (satisfies **c**, **d**, or **e**), assign to `@example/sdk-tooling`** (only if no higher-priority condition applies).  
   - Example: `sdk/src/payments/v2/generated/models/refund.py` also satisfies **c**, **d**, **e**, but **a** and **f** take precedence.

3. **If the path starts with `sdk/tests/` (**b**), assign to `@example/quality`.**  
   - Example: `sdk/tests/payments/model.py` → `@example/quality`.

4. **Default**: Assign to `@example/core` only if none of the above conditions are met.  
   - Example: `sdk/src/utils/config.py` → `@example/core`.

**Unresolved Alternatives:**  
- No evidence yet confirms whether **c**, **d**, or **e** alone (without **a** or **b**) would override **f**.  
- The exact priority of conditions (e.g., whether **a** and **f** always override **c**/**d**/**e**) requires further testing.  

**Future Guidance:**  
- Prioritize **a** (path under `sdk/src/payments/` or `sdk/tests/payments/`) and **f** (`.py` files) first.  
- Use **c**, **d**, or **e** only if **a**/**b** are false.  
- Avoid defaulting to `@example/core` unless all conditions fail.  

**Cited Trajectory:** H09.
