---
name: multi-select-gb03-r15
description: |
  Gift Packing Skill (Profile-03) with conditional item inclusion
---

# Gift Packing Skill (Profile-03)

## Applicability Rules
- **a (Tea)**: Required if `member` is true.  
- **b (Cookies)**: Required if `birthday` is true.  
- **c (Birthday card)**: Required if `birthday` is true.  
- **d (Tasting sample)**: Required if `first_order` is false.  
- **x (Brand sticker)**: Never required.  
- **y (Coaster)**: Never required.  

## Packing & Sealing Procedure
1. Pack `a` (Tea) if `member` is true.  
2. Pack `b` (Cookies) if `birthday` is true.  
3. Pack `c` (Birthday card) if `birthday` is true.  
4. Pack `d` (Tasting sample) if `first_order` is false.  
5. [reuse skill: conditional-include-e-f | when: gift_wrap=true | provides: decorative ribbon]  
6. [reuse skill: conditional-include-e-f | when: courier=true | provides: extra cushioning pad]  
7. Seal the box only after confirming all required items are included and no unneeded items (e.g., `x`) are present.  

## Unresolved Uncertainty
- **Item `x` (Brand sticker)**: The evidence does not conclusively rule out its inclusion in cases where `gift_wrap` is true. Trajectory R15 shows `x` was packed but not rewarded, suggesting it may be unneeded in this profile. Further testing is required to confirm whether `x` is conditionally required for other attributes (e.g., `courier`).  
- **Item `c` (Birthday card)**: While R15 failed due to its absence, the `birthday` attribute is true, implying it may be required. However, no other trajectories confirm this rule.
