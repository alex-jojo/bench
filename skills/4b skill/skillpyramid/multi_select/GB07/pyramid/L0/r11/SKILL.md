---
name: multi-select-gb07-r11
description: |
  Skill: Gift Packing for First Order with Courier Delivery
---

```markdown
# Skill: Gift Packing for First Order with Courier Delivery

## Applicability
- **a (Tea)**: Required when `first_order` is true.  
- **b (Cookies)**: Required when `first_order` is true.  
- **f (Extra cushioning pad)**: Required when `courier` is true.  
- **c (Birthday card)**: Never required when `birthday` is false.  
- **d (Tasting sample)**: Never required (no attribute triggers it).  
- **e (Decorative ribbon)**: Never required (no attribute triggers it).  
- **x (Brand sticker)**: Never required (no attribute triggers it).  
- **y (Coaster)**: Never required (no attribute triggers it).  

## Packing and Sealing Procedure
1. **Pack** `a`, `b`, and `f` based on the order attributes:  
   - `first_order: true` → include `a` and `b`.  
   - `courier: true` → include `f`.  
2. **Seal** the box once all required items are packed (no extra items).  

## Unresolved Uncertainty
- **a and b**: Could also be required by `gift_wrap: false` (untested possibility).  
- **f**: Could be required by `member: false` (untested possibility).  

## Evidence
- **R11**: Success with `a`, `b`, `f` when `first_order: true` and `courier: true`.  
- **R11**: `c` excluded when `birthday: false`.  
- **R11**: Other items (`d`, `e`, `x`, `y`) never packed.  
```
