---
name: multi-select-gb08-r08
description: |
  Gift Box Packing Skill with Reused Cushioning Logic
---

### Gift Box Packing Skill

#### Inclusion Conditions
- **a (Tea)**: Required when `first_order` is true.  
- **b (Cookies)**: Required when `first_order` is true.  
- **e (Decorative ribbon)**: Required when `gift_wrap` is true.  
- **f (Extra cushioning pad)**: Required when `courier` is true (delegated to reuse).  
- **y (Coaster)**: Not required (packed in R08 but earned 0 reward).  
- **c (Birthday card)**: Not required (birthday is false in R08).  
- **d (Tasting sample)**: Not required (absent in R08).  
- **x (Brand sticker)**: Not required (absent in R08).  

#### Procedure
1. Pack **a** and **b** if `first_order` is true.  
2. Pack **e** if `gift_wrap` is true.  
3. [reuse skill: include-extra-cushioning-pad-for-courier | when: courier: true | provides: pack item f]  
4. Seal the box only when all required items are included and no extras.  

#### Unresolved Uncertainty
- **e** is inferred as required for `gift_wrap` (R08 failed without it), but no explicit confirmation exists.  
- **y** is explicitly excluded (R08 reward=0), but no rule yet defines when it *is* required.  

#### Cited Trajectory
- **R08**: Task failed due to missing **e** (decorative ribbon) and including **y** (coaster).  
  - Box: `["a", "b", "f", "y"]` (incorrect).  
  - Reward for **y** was 0, indicating it was unneeded.  

#### Notes
- `member` and `birthday` attributes had no observed impact on item inclusion in this case.  
- No evidence yet links **x** (brand sticker) or **d** (tasting sample) to any condition.
