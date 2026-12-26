---
name: multi-select-gb05-r01
description: |
  Gift-Packing Skill for Profile-14
---

### Gift-Packing Skill for Profile-14

#### Item Inclusion Rules  
- **a (Tea)**: Required when `first_order` is true.  
- **b (Cookies)**: Required when `first_order` is true.  
- **c (Birthday card)**: Never required (order has `birthday`: false).  
- **d (Tasting sample)**: Required when `first_order` is true.  
- **e (Decorative ribbon)**: Required when `gift_wrap` is true.  
- **f (Extra cushioning pad)**: Not observed in this profile; no evidence for inclusion.  
- **x (Brand sticker)**: Not observed in this profile; no evidence for inclusion.  
- **y (Coaster)**: **Never required** (first pack of `y` earned 0 reward, and its presence caused failure).  

#### Procedure  
1. Pack **a (Tea)**, **b (Cookies)**, and **d (Tasting sample)** if `first_order` is true.  
2. Pack **e (Decorative ribbon)** if `gift_wrap` is true.  
3. **Exclude** `y (Coaster)` under all conditions (confirmed by failed attempt R01, where its inclusion caused `task_success`: false).  
4. Seal the box only after all required items are packed.  

#### Uncertainty  
- No evidence for `f` or `x` in this profile; their inclusion conditions remain unresolved.  
- `first_order` and `member` may interact with other attributes, but no conflicting examples are available.  

#### Cited Evidence  
- **R01**: Failed attempt with `y` (coaster) included, earning 0 reward for that step and resulting in `task_success`: false.  
- **R01**: Successful steps for `a`, `b`, `d`, and `e` earned 1 reward each, confirming their inclusion.
