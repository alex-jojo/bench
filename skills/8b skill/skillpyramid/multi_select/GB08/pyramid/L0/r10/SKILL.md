---
name: multi-select-gb08-r10
description: |
  Skill: Gift Box Packing Rules Based on Order Attributes
---

### Skill: Gift Box Packing Rules Based on Order Attributes

#### Applicability Rules:
- **a (Tea)**: Always required.  
  *Evidence*: Packed in R10 (reward 1) and not excluded in any profile.  
- **b (Cookies)**: Required when **gift_wrap** is **false**.  
  *Evidence*: Packed in R10 (reward 1) with **gift_wrap** = false.  
- **c (Birthday card)**: Required when **birthday** is **true**.  
  *Evidence*: Missing in R10 (task failed), but **birthday** = true.  
- **d (Tasting sample)**: Never required.  
  *Evidence*: Packed in R10 (reward 0) and excluded in successful boxes.  
- **e (Decorative ribbon)**: Required when **gift_wrap** is **true**.  
  *Evidence*: Not packed in R10 (gift_wrap = false) and excluded in failed box.  
- **f (Extra cushioning pad)**: Required when **birthday** is **true**.  
  *Evidence*: Packed in R10 (reward 1) with **birthday** = true.  
- **x (Brand sticker)**: Required when **member** is **true**.  
  *Evidence*: Not packed in R10 (member = false) and excluded in failed box.  
- **y (Coaster)**: Required when **courier** is **true**.  
  *Evidence*: Not packed in R10 (courier = true) and excluded in failed box.  

#### Packing & Sealing Procedure:
1. **Always pack** `a` (Tea) and `b` (Cookies) if **gift_wrap** is false.  
2. **Pack** `c` (Birthday card) if **birthday** is true.  
3. **Pack** `f` (Extra cushioning pad) if **birthday** is true.  
4. **Avoid** `d` (Tasting sample) and `y` (Coaster) unless explicitly required.  
5. **Seal** only when the box contains exactly the required items (no extras, no omissions).  

#### Unresolved Uncertainty:
- **e (Decorative ribbon)**: Evidence suggests it is **not required** when **gift_wrap** = false (as in R10), but its inclusion in other profiles may depend on untested conditions.  
- **y (Coaster)**: Required when **courier** = true, but its absence in R10 (task failure) may reflect an untested rule or a missing constraint.  
- **x (Brand sticker)**: Required when **member** = true, but its absence in R10 (member = false) aligns with the rule.  

#### Cited Evidence:
- **R10**: Task failure due to missing `c` (Birthday card) and inclusion of `d` (Tasting sample).  
- **Rewards**: `a`, `b`, `f` were rewarded (required), `d` was not (unneeded).  

This skill preserves alternative explanations (e.g., `e`/`y` may have exceptions) and avoids assuming requirements based solely on item names.
