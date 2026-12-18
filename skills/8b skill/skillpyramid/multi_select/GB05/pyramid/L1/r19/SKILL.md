---
name: multi-select-gb05-r19
description: |
  Gift Box Packing Policy with conditional item selection
---

### Skill: Gift Box Packing Policy with Conditional Item Selection

#### Applicability Rules
- **a (Tea)**: Required when `gift_wrap` is true.  
- **b (Cookies)**: Required when `gift_wrap` is true.  
- **c (Birthday card)**: Required when `birthday` is true.  
- **e (Decorative ribbon)**: Required when `gift_wrap` is true.  
- **f (Extra cushioning pad)**: Required when `gift_wrap` is true.  
- **d (Tasting sample)**: Excluded when `gift_wrap` and `birthday` are true.  
- **x (Brand sticker)**: Excluded when `gift_wrap` is true.  
- **y (Coaster)**: Excluded when `gift_wrap` is true.  

#### Packing and Sealing Procedure
1. [reuse skill: conditional-item-packing-based-on-order-attributes | when: `gift_wrap` or `birthday` is true | provides: attribute-driven item selection]
2. Exclude `d`, `x`, and `y` from the shared skill's output if they appear, as confirmed by trajectory R19.
3. Seal the box only after confirming all required items are included and no unneeded items are present.

#### Unresolved Uncertainty
- **d (Tasting sample)**: Evidence from trajectory R19 confirms exclusion when `gift_wrap` and `birthday` are true, but inclusion may occur under other conditions (e.g., `first_order` = true).
- **x (Brand sticker)** and **y (Coaster)**: No evidence supports their inclusion in this profile, but their applicability depends on untested conditions (e.g., `member` = true or `courier` = false).

#### Cited Evidence
- **Trajectory R19**: The failed attempt included `d` (reward = 0), confirming it is unneeded for `gift_wrap` = true, `birthday` = true. The correct box should exclude `d`, `x`, and `y` when `gift_wrap` is true.
