---
name: CO-co01-h10
description: |
  Skill: Path-based Team Assignment Logic
---

### Skill: Path-based Team Assignment Logic

**Observation:**  
The path `sdk/src/orders/v1/generated/codecs/dispatch_codec.py` triggered the **default** label `@example/core`. This implies none of the three conditions were met. The path includes `generated` (fact **c**), but it lacks `v2` (fact **d**), so the condition **(c AND d)** (→ quality) is false. The path also lacks `models` (fact **e**) and ends in `.py` (fact **f**), so **(e AND f)** (→ sdk-tooling) is false. The first directory after `sdk/src/` is `orders`, not `payments` (fact **a**), and the path does not start with `sdk/tests/` (fact **b**), so **(a AND b)** (→ payments) is false.

**Provisional Rule:**  
- **Condition 1:** `a AND b` → `@example/payments`  
- **Condition 2:** `c AND d` → `@example/quality`  
- **Condition 3:** `e AND f` → `@example/sdk-tooling`  
- **Default:** `@example/core`  

**Unresolved Alternatives:**  
- The combination of `c` (generated) and `f` (.py) is not sufficient to trigger a condition, suggesting that **both** `c` and `d` (or `e` and `f`) must be true for a team label to override the default.  
- No evidence yet confirms whether `d` (v2) or `e` (models) alone would trigger a condition if paired with other facts.  

**Instance-Specific Guidance:**  
- Prioritize checking for **exact matches** of the three conditions in order. If none apply, assign the default.  
- Avoid assuming that partial matches (e.g., `c` alone) imply a team label unless explicitly required by a condition.  

**Cited Trajectory:**  
- **H10** confirms the default label is used when no conditions are met.
