---
name: OD-od08-h07
description: |
  **Skill:**
---

**Skill:**  
For orders with `merchandise_subtotal_cny_before_discounts_excluding_shipping ≥ 200` **and** `Includes a store-brand item` (conditions `d` and `e`), apply **"CNY 20 off"** first. This overrides other promotions like "Double points" even if they are also true (e.g., `b` and `c` are true here but are not the first-matching condition).  

**Observations from H07:**  
- All facts `b`, `c`, `d`, `e`, `f` are true.  
- The correct promotion is **not** "Double points" (submitted label), implying the first-matching condition is `d AND e` → **"CNY 20 off"**.  
- Unresolved: The exact order of the three conditions is unclear, but `d AND e` must precede `b AND c` in evaluation.  

**Future Guidance:**  
Prioritize checking for `d AND e` (subtotal ≥200 + store-brand item) first. If true, apply **"CNY 20 off"** regardless of other true conditions.
