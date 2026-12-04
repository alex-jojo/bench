---
name: OD-od07-h14
description: |
  Skill for Future Cases
---

### Skill for Future Cases

**Observations:**
- **e (store-brand item)** and **f (weekend order)** are true in this case.
- **a (first order)**, **b (member)**, **c (app)**, and **d (subtotal ≥ 200)** are false.

**Condition Mapping:**
- The three conditions must use all six facts once. Since **e** and **f** are true, one of the conditions must include them. The submitted label **"Double points"** was incorrect, implying the correct promotion is not tied to **e** and **f** alone.
- The **default** ("No promotion") is not triggered, as at least one condition is true.

**Unresolved Possibilities:**
- The promotion tied to **e** (store-brand item) and **f** (weekend) could be **"CNY 20 off"** or **"Free shipping"**. However, **"Double points"** was explicitly ruled out by feedback.
- The conditions for **"CNY 20 off"** or **"Free shipping"** likely involve **e** and **f** in combination with other facts (e.g., **d** or **c**), but these were not tested here.

**Instance-Specific Guidance:**
- Prioritize promotions linked to **e** (store-brand) and **f** (weekend) if they are true.
- Avoid assuming **"Double points"** applies unless **a** (first order) or **b** (member) is true.
