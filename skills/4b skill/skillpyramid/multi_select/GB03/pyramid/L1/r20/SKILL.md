---
name: multi-select-gb03-r20
description: |
  Gift Packing for First Order with Member Status
---

# Skill: Gift Packing for First Order with Member Status

## Applicability
- **a (Tea)**: Required when `first_order` is true.  
- **b (Cookies)**: Required when `member` is true.  
- **d (Tasting sample)**: Required when `first_order` is true.  
- **c (Birthday card)**: Not required when `birthday` is false.  
- **e (Decorative ribbon)**: Not required when `gift_wrap` is false.  
- **f (Extra cushioning pad)**: Not required when `gift_wrap` is false.  
- **x (Brand sticker)**: Unresolved; not included in this case but may depend on `member` and `first_order`.  
- **y (Coaster)**: Not required when `gift_wrap` is false.  

## Packing and Sealing Procedure
1. **Pack** `a`, `b`, and `d` if `first_order` is true and `member` is true.  
2. [reuse skill: pack-birthday-card-on-birthday | when: birthday is true | provides: pack c when birthday is true]  
3. **Do not pack** `c`, `e`, `f`, `x`, or `y` if `gift_wrap` is false.  
4. **Seal** the box only when it contains exactly one unit of each required item and no others.  

## Unresolved Uncertainty
- **x (Brand sticker)**: May be required under specific combinations of `member` and `first_order`, but no evidence confirms this.  
- **y (Coaster)**: Not required in this case, but could be conditional on `gift_wrap` or other attributes not tested here.  

## Evidence
- **Trajectory R20**:  
  - `first_order: true`, `member: true`, `gift_wrap: false` → packed `a`, `b`, `d`.  
  - `birthday: false` → `c` not included.  
  - `gift_wrap: false` → `e`, `f`, `y` not included.
