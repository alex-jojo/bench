---
name: multi-select-gb09-r16
description: |
  Gift Box Packing Skill (Profile-04) with reusable cushioning rule
---

# Gift Box Packing Skill (Profile-04)

## Applicability Rules
- **a (Tea)**: Required if `first_order` is true.  
- **b (Cookies)**: Required if `first_order` is true.  
- **c (Birthday card)**: Required if `birthday` is true.  
- **d (Tasting sample)**: Never required.  
- **e (Decorative ribbon)**: Required if `gift_wrap` is true.  
- **x (Brand sticker)**: Required if `first_order` is true.  
- **y (Coaster)**: Required if `first_order` is true.  
- **f (Extra cushioning pad)**: [reuse skill: pack-f-if-courier | when: courier is true | provides: pack f]

## Packing & Sealing Procedure
1. **Pack** items `a`, `b`, `x`, and `y` if `first_order` is true.  
2. **Pack** `e` only if `gift_wrap` is true.  
3. **Avoid** packing `c` or `d` unless explicitly required by `birthday` or other conditions.  
4. **Seal** only when the box contains exactly the required items and no extras.  

## Unresolved Uncertainty
- **Item `e` (Decorative ribbon)**: In this profile (`gift_wrap` = false), it was included but not rewarded, suggesting it may be unneeded. However, it could also be required under conditions not observed here (e.g., `first_order` = true and `gift_wrap` = false).  
- **Item `d` (Tasting sample)**: Not included in this profile, but no explicit rule excludes it. Could be conditionally required under other attributes.  

## Evidence
- **Trajectory R16**: Final box included `e` (unrewarded) and `f`, `x`, `y` (unrewarded), indicating potential overpacking. Task failure confirms incorrect inclusion of non-required items.  
- **Reward patterns**: `a` and `b` were rewarded (required), while `e`, `f`, `x`, `y` were not, implying they were unneeded in this context.
