---
name: multi-select-gb01-r11
description: |
  Gift Packing Skill for Profile: member=true, first_order=true, gift_wrap=false, courier=true, birthday=false with conditional item inclusion
---

# Gift Packing Skill for Profile: member=true, first_order=true, gift_wrap=false, courier=true, birthday=false

## Applicability Rules
- **a (Tea)**: Required when `member` is true and `first_order` is true.  
- **b (Cookies)**: Required when `member` is true and `first_order` is true.  
- **d (Tasting sample)**: Required when `first_order` is true.  
- **c (Birthday card)**: [reuse skill: conditional-item-inclusion | when: birthday=true | provides: birthday card inclusion]
- **e (Decorative ribbon)**: [reuse skill: conditional-item-inclusion | when: gift_wrap=true | provides: decorative ribbon inclusion]
- **f (Extra cushioning pad)**: [reuse skill: conditional-item-inclusion | when: courier=true | provides: extra cushioning pad inclusion]
- **x (Brand sticker)**: Never required in this profile (untested in this case).  
- **y (Coaster)**: Never required (no evidence of inclusion in any profile).  

## Packing & Sealing Procedure
1. Pack `b` (Cookies) first.  
2. Pack `a` (Tea) next.  
3. Pack `d` (Tasting sample) after.  
4. [reuse skill: conditional-item-inclusion | when: courier=true | provides: extra cushioning pad inclusion]
5. [reuse skill: conditional-item-inclusion | when: birthday=true | provides: birthday card inclusion]
6. [reuse skill: conditional-item-inclusion | when: gift_wrap=true | provides: decorative ribbon inclusion]
7. **Do not** include `x` (Brand sticker) or other unlisted items.  
8. Seal the box only after confirming all required items are present.  

## Unresolved Uncertainty
- **x (Brand sticker)**: Untested in this profile. Evidence from R11 shows it was packed but not rewarded, suggesting it may be optional or context-dependent.  
- **y (Coaster)**: No historical data to confirm inclusion or exclusion.  

## Cited Evidence
- **R11**: Task failed due to inclusion of `x` (unrewarded step) and absence of required items (e.g., `e` not included). Final box contained `a`, `b`, `d`, `f`, and `x` (incorrect).
