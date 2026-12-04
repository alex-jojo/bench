---
name: OD-od05-h09
description: |
  Skill for Future Cases
---

### Skill for Future Cases

**Observations:**
- The customer has a **first order** (a), is a **Member** (b), used the **App** (c), has a **subtotal ≥ CNY 200** (d), and includes a **store-brand item** (e). The order was placed on a **weekday** (f is false).
- The submitted label "No promotion" was **incorrect**, indicating at least one of the three conditions applies.

**Provisional Rule:**
- **Condition 1** (evaluated first) likely involves **a (first order) AND b (Member)** → triggers a promotion (e.g., "Double points").
- **Condition 2** might involve **c (App) AND d (subtotal ≥ 200)** → triggers another promotion (e.g., "CNY 20 off").
- **Condition 3** could involve **e (store-brand item) OR f (weekend)** → triggers "Free shipping" (e is true here).

**Unresolved Alternatives:**
- The exact mapping of conditions to labels is not confirmed (e.g., which condition corresponds to which promotion).
- The feedback only rules out "No promotion" for this case but does not specify the correct label.

**Instance-Specific Guidance:**
- If a customer is a **Member** with a **first order**, prioritize checking if **Condition 1** applies (e.g., "Double points").
- Confirm whether **store-brand items** or **app usage** trigger other promotions.
