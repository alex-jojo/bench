---
name: multi-select-gb01-r11
description: |
  Skill: Gift Box Packing Rules for Profile-22
---

### Skill: Gift Box Packing Rules for Profile-22

#### Applicability Rules
- **a (Tea)**: Required if `first_order` is true.  
- **b (Cookies)**: Required if `member` is true.  
- **d (Tasting sample)**: Required if `first_order` is true.  
- **f (Extra cushioning pad)**: Required if `courier` is true.  
- **x (Brand sticker)**: Required only if `gift_wrap` is true.  
- **e (Decorative ribbon)**: Required only if `gift_wrap` is true.  
- **y (Coaster)**: Not included in this case; no clear rule derived.  

#### Packing and Sealing Procedure
1. **Pack required items** based on the order attributes:  
   - For `first_order` = true: include `a` (Tea) and `d` (Tasting sample).  
   - For `member` = true: include `b` (Cookies).  
   - For `courier` = true: include `f` (Extra cushioning pad).  
   - For `gift_wrap` = true: include `x` (Brand sticker) and `e` (Decorative ribbon).  
2. **Avoid unneeded items**: Ensure no extra items (e.g., `x`) are added unless explicitly required.  
3. **Seal** only when the box contains **exactly** the required items (no more, no fewer).  

#### Unresolved Uncertainty
- **Item `y` (Coaster)**: No evidence in this trajectory to determine its inclusion conditions.  
- **Item `b` (Cookies)**: While `member` = true in this case, the rule for `b` could depend on additional attributes not tested here (e.g., `birthday`).  
- **Item `x` (Brand sticker)**: The reward for packing `x` was 0, but this could reflect a false positive (e.g., `x` is required for `member` = true, but the system misclassified it).  

#### Evidence from Trajectory R11
- **Incorrect inclusion**: `x` (Brand sticker) was packed despite `gift_wrap` = false, leading to task failure. This rules out `x` being required for `member` = true.  
- **Correct inclusion**: `a`, `b`, `d`, and `f` were packed and rewarded, aligning with `first_order` = true, `member` = true, and `courier` = true.  

This skill applies to orders with `birthday` = false, `member` = true, `first_order` = true, `gift_wrap` = false, and `courier` = true.
