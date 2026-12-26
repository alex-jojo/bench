---
name: multi-select-gb07-r11
description: |
  Gift Packing Skill (Profile-20) with conditional item inclusion reuse
---

# Gift Packing Skill (Profile-20)

## Applicability Rules
- **a (Tea)**: Required when `first_order` is true. 
- **b (Cookies)**: Required when `first_order` is true. 
- **c (Birthday card)**: Excluded when `birthday`=false. 
- **d (Tasting sample)**: No rule established. 
- **e (Decorative ribbon)**: Excluded when `gift_wrap`=false. 
- **f (Extra cushioning pad)**: Required when `courier` is true. 
- **x (Brand sticker)**: No rule established. 
- **y (Coaster)**: No rule established. 

## Packing & Sealing Procedure
1. [reuse skill: conditional-item-inclusion | when: `first_order` is true | provides: pack `a`]
2. [reuse skill: conditional-item-inclusion | when: `first_order` is true | provides: pack `b`]
3. [reuse skill: conditional-item-inclusion | when: `courier` is true | provides: pack `f`]
4. Seal the box only after confirming exactly these items are present.

## Unresolved Uncertainty
- The inclusion of **a**, **b**, and **f** may depend on `first_order` or `courier`, but no other examples exist to confirm or refute this.
- **e** and **y** could be required for `gift_wrap` or other attributes, but no evidence is available.
- **c** and **d** might be tied to `birthday`, but `birthday`=false in this case, so their absence is not conclusive.
