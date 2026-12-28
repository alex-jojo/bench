---
name: multi-select-gb03-r02
description: |
  Gift Packing Skill for Profile: birthday=false, member=false, first_order=false, gift_wrap=false, courier=true
---

# Gift Packing Skill for Profile: birthday=false, member=false, first_order=false, gift_wrap=false, courier=true

## Applicability
- **a (Tea)**: Required when courier is true.  
- **b (Cookies)**: Required when first_order is false.  
- **c (Birthday card)**: Excluded in successful boxes (birthday is false).  
- **d (Tasting sample)**: Never required (not packed in any successful attempt).  
- **e (Decorative ribbon)**: Required when courier is true.  
- **f (Extra cushioning pad)**: Required when courier is true.  
- **x (Brand sticker)**: Required when courier is true.  
- **y (Coaster)**: Never required (not packed in any successful attempt).  

## Packing and Sealing Procedure
1. **Pack** items `a`, `b`, `e`, `f`, and `x` based on courier and first_order attributes.  
2. [reuse skill: pack-birthday-card-on-birthday | when: birthday is true | provides: pack c (Birthday card) when birthday is true]  
3. **Seal** the box only when it contains exactly one unit of each required item (a, b, e, f, x) and no others.  

## Unresolved Uncertainty
- **b (Cookies)**: Required when first_order is false, but no other attributes explicitly confirm this.  
- **f (Extra cushioning pad)**: Required when courier is true, but no other attributes confirm this.  
- **y (Coaster)**: Never required, but no evidence rules it out definitively.  

## Key Evidence
- **R02**: Failed due to inclusion of `c` (birthday card) when not required.  
- **Rewards**: First successful packs of `e`, `b`, and `a` earned points, confirming their inclusion.  
- **Exclusions**: `c`, `d`, and `y` were never packed in successful attempts.  

## Policy Note
Items are packed based on courier status and first_order, but no single attribute determines all required items. Alternative explanations for `b` and `f` remain unresolved.
