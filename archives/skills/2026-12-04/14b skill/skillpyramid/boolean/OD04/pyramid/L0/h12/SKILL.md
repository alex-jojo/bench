---
name: OD-od04-h12
description: |
  **Skill for Instance H12**
---

**Skill for Instance H12**  
If the order includes a store-brand item **and** was placed on a weekend (facts **e** and **f**), the promotion is **"Free shipping"**. This condition takes precedence over others (e.g., "CNY 20 off" or "Double points") based on the evaluation order. The submitted label "CNY 20 off" was incorrect because the triggering condition for "Free shipping" (e AND f) was met first.  

**Unresolved Alternatives**:  
- The order's subtotal (CNY 86) disqualifies promotions requiring **d** (≥CNY 200).  
- The correct evaluation order of conditions is not explicitly known, but **e AND f** likely precedes conditions involving **b** and **c**.  

**Instance-Specific Guidance**:  
Prioritize checking for **e AND f** (store-brand item + weekend order) first. If true, apply **"Free shipping"**. Otherwise, evaluate other conditions.
