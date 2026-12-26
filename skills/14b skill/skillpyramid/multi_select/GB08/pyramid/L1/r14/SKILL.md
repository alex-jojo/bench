---
name: multi-select-gb08-r14
description: |
  Gift-Packing Skill for Profile-20 with Reused Cushioning Logic
---

### Gift-Packing Skill for Profile-20 with Reused Cushioning Logic

#### Applicability Rules
- **a (Tea)**: Required when `first_order` is true.  
- **b (Cookies)**: Required when `first_order` is true.  
- **f (Extra cushioning pad)**: Delegated to [reuse skill: include-extra-cushioning-pad-for-courier | when: courier: true | provides: adds item f].  
- **d (Tasting sample)**: Not required in this profile (tested as incorrect).  
- **c (Birthday card)**: Not tested (profile has `birthday`: false).  
- **e (Decorative ribbon)**: Not tested (profile has `gift_wrap`: false).  
- **x (Brand sticker)**, **y (Coaster)**: Not tested (no attributes link to these items in this profile).  

#### Packing Procedure
1. Pack **a (Tea)** and **b (Cookies)** when `first_order` is true.  
2. [reuse skill: include-extra-cushioning-pad-for-courier | when: courier: true | provides: adds item f].  
3. Do **not** pack **d (Tasting sample)** or any other items.  
4. Seal the box **only** when the box contains exactly one unit of **a**, **b**, and **f** (if applicable).  

#### Unresolved Uncertainty
- **d (Tasting sample)**: This trajectory shows it is **not required** when `first_order` is true and `courier` is true. However, other conditions (e.g., `birthday`: true) might require it.  
- **e (Decorative ribbon)**, **x (Brand sticker)**, **y (Coaster)**: No evidence links these to the observed attributes in this profile.  

#### Cited Trajectory
- **R14**: Task failed due to inclusion of **d** (Tasting sample), which was not required under the observed conditions (`first_order`: true, `courier`: true).  

> **Note**: This skill is provisional. A single example cannot confirm or rule out all conditions. Further testing is required for items not tested here (e.g., `c`, `e`, `x`, `y`).
