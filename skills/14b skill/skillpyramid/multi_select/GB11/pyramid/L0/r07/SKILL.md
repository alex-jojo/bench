---
name: multi-select-gb11-r07
description: |
  Gift-Packing Skill (Provisional)
---

### Gift-Packing Skill (Provisional)

**Applicability Rules**  
- **a (Tea)**: Included in this case when `courier: true`. No other attributes (birthday, member, first_order, gift_wrap) are known to influence this item.  
- **b (Cookies)**: Included in this case when `courier: true`. No other attributes are known to influence this item.  
- **f (Extra cushioning pad)**: Included in this case when `courier: true`. No other attributes are known to influence this item.  
- **c (Birthday card), d (Tasting sample), e (Decorative ribbon), x (Brand sticker), y (Coaster)**: Not included in this episode. No evidence confirms or rules out their inclusion for this profile.  

**Packing and Sealing Procedure**  
1. Pack items `a`, `b`, and `f` when `courier: true`.  
2. Seal the box after packing exactly one unit of each required item.  

**Unresolved Uncertainty**  
- This rule is based on a single episode (R07) with `courier: true`. No other episodes are available to confirm whether these items are always required for `courier: true` or if other attributes (e.g., `gift_wrap`) might also influence inclusion.  
- The absence of other items in this box does not rule out their inclusion in other scenarios (e.g., `birthday: true` or `gift_wrap: true`).  

**Observation**  
In R07, the successful box contained `["a", "b", "f"]` under `courier: true`. No other attributes were tested in this case.
