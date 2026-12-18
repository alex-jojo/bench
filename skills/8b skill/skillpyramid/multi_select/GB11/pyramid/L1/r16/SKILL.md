---
name: multi-select-gb11-r16
description: |
  Gift Packing Skill (Provisional) with conditional item inclusion
---

# Gift Packing Skill (Provisional)

## Applicability Rules
[reuse skill: conditional-item-inclusion | when: gift_wrap=true | provides: Tea inclusion]
[reuse skill: conditional-item-inclusion | when: member=true | provides: Cookies inclusion]
[reuse skill: conditional-item-inclusion | when: first_order=true | provides: Tasting sample inclusion]
[reuse skill: conditional-item-inclusion | when: gift_wrap=true | provides: Decorative ribbon inclusion]

## Unresolved Cases
- **c (Birthday card)**: Not included in R16 despite `birthday`=true. Could be conditional on other attributes (e.g., `courier`=false or `member`=true), but no evidence rules this out.  
- **f (Extra cushioning pad)**: No inclusion pattern identified. May depend on unobserved attributes or exceptions.  
- **x (Brand sticker)**: No inclusion pattern identified. May depend on unobserved attributes or exceptions.  
- **y (Coaster)**: No inclusion pattern identified. May depend on unobserved attributes or exceptions.  

## Packing & Sealing Procedure
1. Execute conditional item inclusion rules for `a`, `b`, `d`, and `e` based on their respective attributes.  
2. Seal when all required items are packed (no extra items).  

## Uncertainties
- The absence of `c` (Birthday card) in R16 despite `birthday`=true suggests it may not be universally required, but this is untested.  
- No evidence confirms or denies the necessity of `f`, `x`, or `y` under any conditions.
