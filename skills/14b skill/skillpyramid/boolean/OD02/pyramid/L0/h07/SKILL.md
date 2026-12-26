---
name: OD-od02-h07
description: |
  **Skill:**
---

**Skill:**  
For orders with `prior_completed_orders = 0` (a) and `merchandise_subtotal_cny_before_discounts_excluding_shipping >= 200` (d), the promotion is **"CNY 20 off"**. This overrides other potential conditions (e.g., membership/app usage for "Double points" or store-brand/weekend for "Free shipping").  

**Observations from H07:**  
- a (first order) and d (subtotal ≥ 200) are **true**, triggering "CNY 20 off".  
- e (store-brand item) and f (weekend) are **false**, ruling out "Free shipping".  
- b (member) and c (app) are **true**, but their condition (likely "Double points") is **not evaluated** because earlier conditions took precedence.  

**Unresolved Alternatives:**  
- The exact ordering of conditions (e.g., whether "a AND d" is prioritized over "b AND c") is unclear.  
- No evidence yet confirms if "Double points" applies to members using the app.  

**Instance-Specific Guidance:**  
Always check if `a AND d` applies first (for "CNY 20 off"), as it is explicitly met here. Avoid assuming "Free shipping" unless e or f is true.
