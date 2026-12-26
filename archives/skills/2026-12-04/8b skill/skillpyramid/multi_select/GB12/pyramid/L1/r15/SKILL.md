---
name: multi-select-gb12-r15
description: |
  Gift Box Packing Skill (Profile-27) with conditional item inclusion and courier-specific rules
---

# Gift Box Packing Skill (Profile-27)

## Applicability Rules
- **a (Tea)**: Required when `gift_wrap` is true (via shared logic).  
- **b (Cookies)**: Required when `gift_wrap` is true (via shared logic).  
- **c (Birthday card)**: Required when `birthday` is true (via shared logic).  
- **d (Tasting sample)**: Required when `first_order` is true (via shared logic).  
- **f (Extra cushioning pad)**: Required when `courier` is true.  
- **e (Decorative ribbon)**: Not included in this profile.  
- **x (Brand sticker)**: Not included in this profile.  
- **y (Coaster)**: Not included in this profile.  

## Packing & Sealing Procedure
1. [reuse skill: conditional-item-inclusion-based-on-order-attributes | when: gift_wrap, birthday, first_order, member | provides: a, b, c, d inclusion]  
2. If `courier` is true, include **f (Extra cushioning pad)**.  
3. Seal the box when it contains exactly the items specified by the active attributes (no extras, no omissions).  

## Unresolved Uncertainty
- **e, x, y** inclusion conditions are not determined by this profile. Their rules may depend on combinations of attributes not observed here (e.g., `member` or interactions between `courier` and `gift_wrap`).  

## Cited Evidence
- **Trajectory R15**: Successful box includes **a**, **b**, **c**, **d**, **f** when `birthday`=true, `gift_wrap`=true, `courier`=true.  
- **Excluded items**: **e**, **x**, **y** are not included, but their rules remain untested.
