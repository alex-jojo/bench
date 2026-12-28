---
name: OD-od02-h13
description: |
  The order meets condition **a** (first order) and **b** (member status), and **d** (subtotal ≥ 200), **f** (Saturday). However, **e** (store-brand item) is false, and **c** (app) is true. The three conditions must collectively use all six facts once. Evaluating in order: **a** is true, so the promotion is determined by **a**. The feedback confirms the submitted label \"CNY 20 off\" is incorrect, ruling out this condition. Thus, **a** must map to \"Double points\" (as the correct label), while \"CNY 20 off\" is invalid. The remaining conditions (b, c, d, f, e) are untested but could map to other promotions.
---

The order meets condition **a** (first order) and **b** (member status), and **d** (subtotal ≥ 200), **f** (Saturday). However, **e** (store-brand item) is false, and **c** (app) is true. The three conditions must collectively use all six facts once. Evaluating in order: **a** is true, so the promotion is determined by **a**. The feedback confirms the submitted label "CNY 20 off" is incorrect, ruling out this condition. Thus, **a** must map to "Double points" (as the correct label), while "CNY 20 off" is invalid. The remaining conditions (b, c, d, f, e) are untested but could map to other promotions. 

**Skill**:  
If the first order (a) is true, the promotion is "Double points". If "CNY 20 off" is submitted, it is incorrect. Unresolved alternatives include "Free shipping" or "No promotion" for other conditions.  

**Instance-specific guidance**:  
- **a** (first order) → "Double points" (confirmed via feedback).  
- **b** (member) and **d** (subtotal ≥ 200) may map to "CNY 20 off" or "Free shipping".  
- **e** (store-brand item) is false, so it cannot trigger promotions.  
- **c** (app) and **f** (Saturday) may combine with other facts for promotions.  

**Unresolved alternatives**:  
- The mapping of **b**, **d**, **f**, and **c** to promotions remains unknown.  
- "No promotion" could apply if none of the conditions are true.
