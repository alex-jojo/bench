---
name: multi-select-gb11-r01
description: |
  Provisional Gift-Packing Skill
---

### Provisional Gift-Packing Skill

#### **Item Inclusion Conditions**  
- **a (Tea)**: Required when `courier` is true. Observed in R01 (courier: true) and rewarded.  
- **b (Cookies)**: Required when `member` is true. Observed in R01 (member: true) and rewarded.  
- **c (Birthday card)**: Never required when `birthday` is false. Not packed in R01 (birthday: false).  
- **d (Tasting sample)**: Required when `first_order` is false. Observed in R01 (first_order: false) and rewarded.  
- **e (Decorative ribbon)**: Unresolved. Not packed in R01, but `courier` is true (which might imply need for padding or ribbon).  
- **f (Extra cushioning pad)**: Required when `courier` is true. Observed in R01 (courier: true) and rewarded.  
- **x (Brand sticker)**: **Not required** when `gift_wrap` is false. Packed in R01 (gift_wrap: false) but rewarded 0, indicating it was unneeded.  
- **y (Coaster)**: Unresolved. Not packed in R01; no evidence for inclusion or exclusion.  

#### **Packing and Sealing Procedure**  
1. Pack `a`, `b`, and `f` if `courier` is true.  
2. Pack `d` if `first_order` is false.  
3. Skip `x` if `gift_wrap` is false.  
4. Seal the box **only** when all required items are included and no unneeded items (e.g., `x`) are present.  

#### **Unresolved Uncertainty**  
- **e (Decorative ribbon)**: No evidence confirms or rules out inclusion in this profile.  
- **y (Coaster)**: No evidence confirms or rules out inclusion.  
- **d (Tasting sample)**: Its inclusion when `first_order` is false (as in R01) is untested in other profiles.  

#### **Observations from R01**  
- Task failure occurred due to inclusion of `x` (Brand sticker), which was unneeded (`gift_wrap`: false).  
- Correct items likely include `a`, `b`, `d`, `f` but exclude `x`.  
- Evidence **rules out** `x` under `gift_wrap`: false.  
- **Untested possibility**: Whether `e` or `y` are required for `courier`: true.  

> *Note: A single example cannot establish universal rules. Further data is needed to confirm conditions for `e`, `y`, and `d`.*
