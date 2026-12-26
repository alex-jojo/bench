---
name: multi-select-gb07-r15
description: |
  Gift-Packing Skill (Provisional)
---

### Gift-Packing Skill (Provisional)

#### **Item Inclusion Conditions**
- **a (Tea)**: Required when `birthday` is true and `first_order` is true.  
- **b (Cookies)**: Required when `first_order` is true.  
- **c (Birthday card)**: Required when `birthday` is true.  
- **e (Decorative ribbon)**: Required when `gift_wrap` is true.  
- **x (Brand sticker)**: Not required (tested as unneeded in this profile).  

#### **Packing Procedure**
1. Pack one unit of **a (Tea)**, **b (Cookies)**, **c (Birthday card)**, and **e (Decorative ribbon)** if their respective conditions are met.  
2. Avoid packing **x (Brand sticker)** or any other items not explicitly required by the order attributes.  
3. Seal the box only when exactly one unit of each required item is present.  

#### **Unresolved Uncertainty**
- **d (Tasting sample)**, **f (Extra cushioning pad)**, **y (Coaster)**: No evidence of inclusion or exclusion in this profile.  
- **x (Brand sticker)**: This example shows it is unneeded for this profile, but further data is required to confirm if it is ever required under other attribute combinations.  

#### **Observation Context**
- **Trajectory ID**: R15  
- **Order Attributes**: `birthday=true`, `first_order=true`, `gift_wrap=true`  
- **Failed Box Contents**: `[a, b, c, e, x]` (task_success=false). The inclusion of **x** (Brand sticker) likely caused the failure, as it was not rewarded.  

#### **Notes**
- This rule applies only to profiles with `birthday=true`, `first_order=true`, and `gift_wrap=true`.  
- A single example cannot confirm absolute rules (e.g., "always required" or "never required"). Alternative explanations (e.g., `member=true` influencing item selection) remain untested.
