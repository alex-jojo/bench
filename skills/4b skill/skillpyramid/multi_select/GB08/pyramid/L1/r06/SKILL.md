---
name: multi-select-gb08-r06
description: |
  Gift Packing Skill for Profile-11 with courier integration
---

# Gift Packing Skill for Profile-11

## Applicability
- **a (Tea)**: Required when `birthday` and `gift_wrap` are true.  
- **b (Cookies)**: Required when `birthday` and `gift_wrap` are true.  
- **c (Birthday card)**: Required when `birthday` is true.  
- **d (Tasting sample)**: Required when `birthday` and `gift_wrap` are true.  
- **e (Decorative ribbon)**: Required when `gift_wrap` is true.  
- **f (Extra cushioning pad)**: Required when `courier` is true.  
- **x (Brand sticker)**: Untested (not included in successful box).  
- **y (Coaster)**: Untested (not included in successful box).  

## Packing and Sealing Procedure
1. [reuse skill: pack-courier-items when: courier is true provides: pack a, b, f]  
2. If courier is false, pack items `a`, `b`, `c`, `d`, and `e` if the order has `birthday: true` and `gift_wrap: true`.  
3. **Seal** the box once it contains exactly one unit of each required item and no others.  

## Unresolved Uncertainty
- **x (Brand sticker)** and **y (Coaster)**: No evidence in this trajectory to confirm inclusion or exclusion.  
- **d (Tasting sample)**: May depend on `birthday` and `gift_wrap`, but could also be influenced by other factors (e.g., `member` or `courier`).  

## Evidence Cited
- **R06**: Successful box includes `a`, `b`, `c`, `d`, `e` when `birthday: true`, `gift_wrap: true`.  
- **R06**: `f` is included when `courier: true`, as per the reused skill.  
- **R06**: `x`, `y` are not included in the sealed box, but this does not rule out their inclusion in other scenarios.  

## Reuse Integration
[reuse skill: pack-courier-items when: courier is true provides: pack a, b, f]
