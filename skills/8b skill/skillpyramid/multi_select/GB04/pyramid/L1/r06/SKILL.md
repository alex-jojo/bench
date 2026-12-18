---
name: multi-select-gb04-r06
description: |
  Gift Box Packing Skill with Base Gift Wrap Requirements
---

## Gift Box Packing Skill (Provisional)

### Applicability Rules
- **Item c (Birthday card)**: Required if `birthday` is true.  
  *Evidence*: Trajectory R06 includes `c` when `birthday` is true.  
- **Item f (Extra cushioning pad)**: Required if `courier` is true.  
  *Evidence*: Trajectory R06 includes `f` when `courier` is true.  
- **Item b (Cookies)**: Required if `first_order` is true.  
  *Evidence*: Trajectory R06 includes `b` when `first_order` is true.  
- **Items x (Brand sticker) and y (Coaster)**: No evidence for inclusion or exclusion.  
  *Uncertainty*: Rules for these items remain unresolved with current data.

### Packing Procedure
1. [reuse skill: gift-wrap-base-items | when: gift_wrap is true | provides: base items a, b, e]  
2. Pack `c` if `birthday` is true.  
3. Pack `f` if `courier` is true.  
4. Pack `b` if `first_order` is true.  
5. Seal only after confirming all required items are included and no extras are present.

### Resolved Constraints
- **Base Items**: `a`, `b`, and `e` are included via the base skill when `gift_wrap` is true.  
- **Unresolved**: Rules for `x` and `y` require further data.  
- **Contradiction**: No direct conflict in R06; task failure may stem from missing `e` or other untested factors.
