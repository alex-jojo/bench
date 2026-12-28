---
name: multi-select-gb10-r15
description: |
  Provisional Skill: Gift Box Packing for Order Attributes
---

```markdown
# Provisional Skill: Gift Box Packing for Order Attributes

## Applicability
- **a (Tea)**: Required when `first_order` is true and `member` is true.  
- **b (Cookies)**: Required when `first_order` is true and `member` is true.  
- **c (Birthday card)**: Never required when `birthday` is false.  
- **d (Tasting sample)**: Required when `first_order` is true and `member` is true.  
- **e (Decorative ribbon)**: Untested possibility (may be required for `gift_wrap` true, but evidence rules it out here).  
- **f (Extra cushioning pad)**: Required when `member` is true and `first_order` is true.  
- **x (Brand sticker)**: Untested possibility (may be required for `member` true, but evidence rules it out here).  
- **y (Coaster)**: Untested possibility (may be required for `courier` false, but evidence rules it out here).  

## Packing and Sealing Procedure
1. **Pack** items `a`, `b`, `d`, and `f` if `first_order` is true and `member` is true.  
2. **Seal** the box only after confirming exactly one unit of each required item is present.  
3. **Do not** pack `c`, `e`, `x`, or `y` unless explicitly required by other attributes (e.g., `gift_wrap` true).  

## Unresolved Uncertainty
- **e (Decorative ribbon)**: Not packed in this case, but may be required if `gift_wrap` is true.  
- **x (Brand sticker)**: Not packed, but may be required for `member` true.  
- **y (Coaster)**: Not packed, but may be required for `courier` false.  

## Evidence
- **Trajectory R15**: Ordered with `birthday: false`, `member: true`, `first_order: true`, `gift_wrap: false`, `courier: false`.  
  - **Packed items**: `f`, `b`, `a`, `d` (4 items).  
  - **Sealed box**: Contains 4 items, but `task_success` was false, suggesting additional items may be required.  
  - **Reward**: 1 for first packs of `f`, `b`, `a`, `d`.  
  - **Unpacked items**: `c`, `e`, `x`, `y` (no rewards for these).  

## Note
This skill is based on a single trajectory and may require refinement with additional examples. The sealed box in R15 may have been incomplete, but the policy requires exact item counts for `task_success`.  
```
