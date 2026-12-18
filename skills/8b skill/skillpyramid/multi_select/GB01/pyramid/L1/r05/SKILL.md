---
name: multi-select-gb01-r05
description: |
  Gift Box Packing Skill (Profile-29) with conditional item inclusion
---

## Applicability Rules
- **c (Birthday card)**: Required if `birthday` is true. [reuse skill: conditional-item-inclusion | when: birthday is true | provides: include c]  
- **e (Decorative ribbon)**: Required if `gift_wrap` is true. [reuse skill: conditional-item-inclusion | when: gift_wrap is true | provides: include e]  
- **f (Extra cushioning pad)**: Required if `courier` is true. [reuse skill: conditional-item-inclusion | when: courier is true | provides: include f]  
- **b (Cookies)**: Required if `first_order` is true.  
- **a (Tea)**: Untested possibility.  
- **x (Brand sticker)**: Never required.  
- **y (Coaster)**: Never required.  

## Packing & Sealing Procedure
1. [reuse skill: conditional-item-inclusion | when: birthday is true | provides: include c]  
2. [reuse skill: conditional-item-inclusion | when: gift_wrap is true | provides: include e]  
3. [reuse skill: conditional-item-inclusion | when: courier is true | provides: include f]  
4. Pack `b` (cookies) if `first_order` is true.  
5. Avoid packing `a`, `x`, or `y` unless explicitly required by other attributes.  
6. Seal only when the box contains exactly the required items (no extras).  

## Unresolved Uncertainty
- **Item `a` (Tea)**: May or may not be required in cases where `first_order` is true, but no other trajectories confirm this.  
- **Item `x` (Brand sticker)**: Evidence rules out its necessity for this profile, but its inclusion in this attempt suggests alternative scenarios (e.g., membership-based requirements).
