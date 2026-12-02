---
name: multi-select-gb09-r11
description: |
  Skill: Gift Box Packing Rules Based on Order Attributes
---

### Skill: Gift Box Packing Rules Based on Order Attributes

#### Applicability Rules
- **a (Tea)**: Required if `first_order` is true.  
  *Evidence*: Packed in R11 (first_order: true), but task failed. Unresolved if this is correct or an error.  
- **b (Cookies)**: Required if `member` is true.  
  *Evidence*: Packed in R11 (member: true), rewarded (1). Unresolved if this is correct.  
- **c (Birthday card)**: Required if `birthday` is true.  
  *Evidence*: Not packed in R11 (birthday: false). Untested possibility for `birthday` = true.  
- **d (Tasting sample)**: Required if `first_order` is true.  
  *Evidence*: Packed in R11 (first_order: true), rewarded (1). Unresolved if this is correct.  
- **e (Decorative ribbon)**: Required if `gift_wrap` is true.  
  *Evidence*: Packed in R11 (gift_wrap: true), rewarded (1). Untested possibility for `gift_wrap` = false.  
- **f (Extra cushioning pad)**: [reuse skill: pack-f-if-courier | when: courier is true | provides: pack f]  
  *Evidence*: Packed in R11 (courier: true), rewarded (1). Untested possibility for `courier` = false.  
- **x (Brand sticker)**: Never required.  
  *Evidence*: Not packed in R11. Unresolved if exceptions exist.  
- **y (Coaster)**: Required if `gift_wrap` is true.  
  *Evidence*: Packed in R11 (gift_wrap: true), rewarded (0 for first pack). Unresolved if this is correct or an error.  

#### Packing and Sealing Procedure
1. **Pack** items based on the above rules, prioritizing required items first.  
2. **Seal** the box when it contains exactly one unit of every required item and no others.  

#### Unresolved Uncertainty
- **R11's failure** may indicate that items like `y` (coaster) or `a` (tea) were incorrectly included, but this cannot be confirmed without additional examples.  
- **Gift_wrap** and **courier** attributes may have overlapping requirements (e.g., `f` and `y`), but this is untested.  
- **First_order** and **member** attributes may both influence item selection, but their interaction is unresolved.  

#### Cited Evidence
- **R11**: Trajectory ID "R11" shows packing of `y`, `b`, `f`, `e`, `d`, `a` with `gift_wrap` = true, `courier` = true, `first_order` = true, `member` = true. Task success was false, but step rewards suggest some items were correctly included.
