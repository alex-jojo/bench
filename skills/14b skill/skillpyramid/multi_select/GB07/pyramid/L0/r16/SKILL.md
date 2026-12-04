---
name: multi-select-gb07-r16
description: |
  Gift-Packing Skill for Profile-17
---

### Gift-Packing Skill for Profile-17

#### **Item Inclusion Conditions**  
- **`a` (Tea)**: Required when `birthday` is **true** (observed in R16, step 3: reward = 1).  
- **`b` (Cookies)**: Required when `birthday` is **true** (observed in R16, step 4: reward = 1).  
- **`c` (Birthday card)**: Required when `birthday` is **true** (R16 failed due to absence of `c`, implying it was required).  
- **`f` (Extra cushioning pad)**: Required when `courier` is **true** (R16, step 1: reward = 1).  
- **`y` (Coaster)**: **Not required** (R16, step 2: reward = 0, indicating an unneeded item).  

#### **Procedure**  
1. Pack **`f`** if `courier` is **true**.  
2. Pack **`a`**, **`b`**, and **`c`** if `birthday` is **true**.  
3. Seal the box only when all required items are included and no unneeded items are present.  

#### **Unresolved Uncertainty**  
- **`e` (Decorative ribbon)**, **`x` (Brand sticker)**, and **`d` (Tasting sample)**: No evidence in R16 to determine inclusion conditions.  
- **`y` (Coaster)**: Confirmed not required in this context, but its use in other profiles (e.g., `gift_wrap` = true) remains untested.  

#### **Evidence**  
- R16: Task failed due to missing `c` (Birthday card) and inclusion of unneeded `y` (Coaster).  
- Rewards for `a`, `b`, and `f` confirm their requirement under `birthday` = true and `courier` = true.  

This skill applies to **profile-17** and is provisional, as single-episode data cannot confirm universal rules.
