---
name: multi-select-gb12-r02
description: |
  When to use multi-select-gb12-r02.
---

### Skill: Gift Box Packing Policy for Profile-14

#### Applicability
- **a (Tea)**: Required if `first_order` is true.  
- **b (Cookies)**: Required if `first_order` is true.  
- **c (Birthday card)**: Required if `birthday` is true.  
- **d (Tasting sample)**: Required if `gift_wrap` is true.  
- **e (Decorative ribbon)**: Required if `gift_wrap` is true.  
- **f (Extra cushioning pad)**: Not required in this case; unresolved.  
- **x (Brand sticker)**: Not required in this case; unresolved.  
- **y (Coaster)**: Not required in this case; unresolved.  

#### Packing and Sealing Procedure
1. [reuse skill: attribute-based-item-selection-and-sealing | when: order attributes are evaluated | provides: determine required items and seal when exactly one unit of each is packed]  
2. Seal the box only when it contains exactly one unit of each required item (as determined by the above rules) and no other items.  

#### Unresolved Uncertainties
- **f, x, y**: No evidence in this trajectory to determine their inclusion conditions. They may be required under other unobserved attributes (e.g., `member`, `courier`) or not at all.  
- **d and e**: While both are included when `gift_wrap` is true, their inclusion could also depend on `first_order` or other attributes not explicitly tied to this trajectory.  
- **c**: Excluded when `birthday` is false, but this does not rule out scenarios where `birthday` is true and `c` is required.  

#### Evidence Cited
- **R02**: Successful sealing with `box` = `["d", "a", "b", "e"]` under `birthday: false`, `gift_wrap: true`, `first_order: true`.  
- **Unsuccessful cases**: Not provided, but the policy allows for alternative explanations (e.g., `f`, `x`, `y` may be excluded in this profile).
