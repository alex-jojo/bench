---
name: multi-select-gb01-r18
description: |
  Gift Packing Skill (Provisional)
---

```markdown
# Gift Packing Skill (Provisional)

## Applicability Rules
- **c (Birthday card)**: Required when `birthday` is true.  
  *Evidence*: Trajectory R18 includes `c` when `birthday: true`.  
- **a (Tea)**: Required when `first_order` is true.  
  *Evidence*: Trajectory R18 includes `a` when `first_order: true`.  
- **b (Cookies)**: Required when `first_order` is true.  
  *Evidence*: Trajectory R18 includes `b` when `first_order: true`.  
- **e (Decorative ribbon)**: Required when `gift_wrap` is true.  
  *Evidence*: Trajectory R18 excludes `e` when `gift_wrap: true`, leading to `task_success: false`.  
- **x (Brand sticker)**: Required when `gift_wrap` is true.  
  *Evidence*: Trajectory R18 excludes `x` when `gift_wrap: true`, leading to `task_success: false`.  

## Packing & Sealing Procedure
1. **Pack** items based on the following order:  
   - `c` (Birthday card) if `birthday: true`.  
   - `a` (Tea) and `b` (Cookies) if `first_order: true`.  
   - `e` (Decorative ribbon) and `x` (Brand sticker) if `gift_wrap: true`.  
2. **Seal** the box only after confirming all required items are included.  

## Unresolved Uncertainty
- **e and x**: The failure in R18 suggests they are required for `gift_wrap: true`, but this is not confirmed by other trajectories.  
- **Alternative**: `e` or `x` might be conditionally required based on additional attributes (e.g., `member` or `courier`), but no evidence supports this.  
``` 

**Note**: This skill is based on a single trajectory (R18). Further validation with other examples is needed to resolve ambiguities.
