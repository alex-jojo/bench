---
name: multi-select-gb09-r16
description: |
  Skill: Gift Packing for First Order (first_order: true)
---

```markdown
# Skill: Gift Packing for First Order (first_order: true)

## Applicability
- **a (Tea)**: Required when `first_order` is true.  
- **b (Cookies)**: Required when `first_order` is true.  
- **c (Birthday card)**: Never required (birthday is false).  
- **d (Tasting sample)**: Never required (no attribute links).  
- **e (Decorative ribbon)**: Untested possibility (packed in R16 but not required).  
- **f (Extra cushioning pad)**: Untested possibility (packed in R16 but not required).  
- **x (Brand sticker)**: Untested possibility (packed in R16 but not required).  
- **y (Coaster)**: Untested possibility (packed in R16 but not required).  

## Packing and Sealing Procedure
1. **Pack `a` (Tea)**: First successful pack earns 1 point.  
2. **Pack `b` (Cookies)**: First successful pack earns 1 point.  
3. **Seal** when exactly one unit of `a` and `b` is present.  

## Unresolved Uncertainty
- **e, f, x, y**: No evidence confirms their inclusion in this profile. R16 shows these items were packed but not required, suggesting they may be unneeded in this case. Further trajectories with different attributes (e.g., `birthday: true`, `gift_wrap: true`) could clarify their necessity.  
- **c (Birthday card)**: Explicitly not required here (birthday is false), but no rule excludes it in general.  

## Cited Evidence
- **R16**: Packed `a`, `b`, `e`, `x`, `y`, `f` but failed due to extra items. Rewards for `a` and `b` confirm their requirement.  
- **Policy**: Items are required by at most two attributes. `a` and `b` align with `first_order: true`, while others lack attribute links.  
```
