---
name: multi-select-gb08-r12
description: |
  When to use multi-select-gb08-r12.
---

# Gift Packing Skill for Profile-12

## Applicability
- **a (Tea)**: Required when `first_order` is true.  
- **b (Cookies)**: Required when `first_order` is true.  
- **e (Decorative ribbon)**: Required when `gift_wrap` is true.  
- **c (Birthday card)**: Never required when `birthday` is false.  
- **d (Tasting sample)**: Not required in this profile (uncertain, untested).  
- **f (Extra cushioning pad)**: Not required in this profile (uncertain, untested).  
- **x (Brand sticker)**: Not required in this profile (uncertain, untested).  
- **y (Coaster)**: Not required in this profile (uncertain, untested).  

## Packing and Sealing Procedure
1. Pack items `a`, `b`, and `e` if `first_order` is true and `gift_wrap` is true.  
2. [reuse skill: pack-courier-items | when: courier is true | provides: packing a, b, f]  
3. Seal the box only when it contains exactly one unit of each required item (no extras, no missing items).  

## Unresolved Uncertainty
- Items **d, f, x, y** may be required under other attribute combinations (e.g., `member`, `birthday`, or `courier`), but no evidence confirms this in this profile.  
- The inclusion of `a` and `b` could depend on both `first_order` and `gift_wrap` (untested possibility).  

## Evidence Cited
- **Trajectory R12**: `first_order: true`, `gift_wrap: true` → packed `a`, `b`, `e`; sealed successfully.  
- **Trajectory R12**: `birthday: false` → `c` not included.
