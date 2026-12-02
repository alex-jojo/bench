---
name: OD-od12-h02
description: |
  The example shows that when the customer is a first-order (a = true), the promotion applied is \"CNY 20 off\". This contradicts the initial assumption that \"Double points\" would be the default for a first order. The conditions likely prioritize **a (first order)** as the first check, mapping directly to \"CNY 20 off\", while **b (member) and c (app)** together trigger \"Double points\", and **d/e/f** trigger \"Free shipping\". The default is \"No promotion\" when none of the conditions apply.
---

The example shows that when the customer is a first-order (a = true), the promotion applied is "CNY 20 off". This contradicts the initial assumption that "Double points" would be the default for a first order. The conditions likely prioritize **a (first order)** as the first check, mapping directly to "CNY 20 off", while **b (member) and c (app)** together trigger "Double points", and **d/e/f** trigger "Free shipping". The default is "No promotion" when none of the conditions apply.

**Skill:**  
If the customer is a first-order (a = true), the promotion is **"CNY 20 off"**. However, this is an untested possibility, as the conditions may not align with typical expectations. The example confirms this label is correct for this instance, but other configurations (e.g., "Double points" for a = true) remain unresolved.  

**Unresolved Alternatives:**  
- Could the first condition (a) map to "Double points" instead?  
- Could the second condition (b and c) map to "CNY 20 off"?  

**Guidance:**  
Prioritize **a (first order)** as the first condition, but verify that the promotion label matches the example's outcome. The example confirms "CNY 20 off" is valid for a = true, but other mappings require further observations.
