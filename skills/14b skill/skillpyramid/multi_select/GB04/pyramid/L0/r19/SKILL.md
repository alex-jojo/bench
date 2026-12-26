---
name: multi-select-gb04-r19
description: |
  Provisional Gift-Packing Skill
---

### Provisional Gift-Packing Skill

#### Applicability Rules  
- **a (Tea)**: Required when `first_order` is true.  
- **b (Cookies)**: Required when `first_order` is true.  
- **d (Tasting sample)**: Required when `first_order` is true.  
- **e (Decorative ribbon)**: Required when `gift_wrap` is true.  
- **x (Brand sticker)**: Not required in this case (observed as unneeded in R19).  

#### Packing and Sealing Procedure  
1. Pack **e** (Decorative ribbon) if `gift_wrap` is true.  
2. Pack **a**, **b**, and **d** if `first_order` is true.  
3. Avoid packing **x** (Brand sticker) unless additional conditions (not observed here) apply.  
4. Seal the box only when exactly one unit of each required item is present and no unneeded items (e.g., **x**) are included.  

#### Unresolved Uncertainty  
- **x (Brand sticker)**: No evidence confirms or rules out its inclusion under other conditions (e.g., `member` or `courier`).  
- **c (Birthday card)**: Not tested in this trajectory (no `birthday` cases observed).  
- **f (Extra cushioning pad)**, **y (Coaster)**: No observed inclusion or exclusion in this profile.  

#### Cited Trajectory  
- **R19**: Task failed due to inclusion of **x** (reward 0) despite correct inclusion of **e**, **a**, **b**, and **d**.  

This skill is provisional and applies to the observed profile (`first_order` true, `gift_wrap` true). Alternative explanations (e.g., `x` required for `member` status) remain unresolved.
