---
name: multi-select-gb11-r04
description: |
  Gift-Packing Skill for Profile-04
---

### Gift-Packing Skill for Profile-04

#### Item Inclusion Rules
- **a (Tea)**: Required when `first_order` is true (observed in R04).  
- **b (Cookies)**: Required when `first_order` is true (observed in R04).  
- **c (Birthday card)**: **Not required** when `birthday` is false (R04 failed due to inclusion of c).  
- **d (Tasting sample)**: Required when `first_order` is true (observed in R04).  
- **e (Decorative ribbon)**, **f (Extra cushioning pad)**, **x (Brand sticker)**, **y (Coaster)**: No evidence for inclusion in this profile.  

#### Procedure
1. Pack **a (Tea)**, **b (Cookies)**, and **d (Tasting sample)**.  
2. Avoid packing **c (Birthday card)** when `birthday` is false.  
3. Seal the box after packing exactly one unit of each required item.  

#### Uncertainty
- **d (Tasting sample)** may be linked to `gift_wrap` (which was false in R04), but its inclusion here suggests `first_order` alone could trigger it. Further data is needed to confirm.  
- No evidence rules out other attributes (e.g., `member`, `courier`) affecting item inclusion in this profile.  

#### Cited Trajectory
- **R04**: Task failed due to incorrect inclusion of **c** (Birthday card) when `birthday` was false. Rewards confirmed **a**, **b**, and **d** as required.
