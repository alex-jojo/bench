---
name: multi-select-gb11-r18
description: |
  Skill: Gift Box Packing for Birthday with Courier Delivery
---

```markdown
# Skill: Gift Box Packing for Birthday with Courier Delivery

## Applicability
- **a (Tea)**: Required when `birthday` is true and `courier` is true.  
- **c (Birthday card)**: Always required when `birthday` is true.  
- **f (Extra cushioning pad)**: Required when `courier` is true.  
- **b (Cookies)**: Untested possibility; evidence does not confirm or rule it out.  
- **d (Tasting sample)**: Untested possibility; evidence does not confirm or rule it out.  
- **e (Decorative ribbon)**: Untested possibility; evidence does not confirm or rule it out.  
- **x (Brand sticker)**: Untested possibility; evidence does not confirm or rule it out.  
- **y (Coaster)**: Untested possibility; evidence does not confirm or rule it out.  

## Packing and Sealing Procedure
1. **Pack** `a` (Tea) if `birthday` is true and `courier` is true.  
2. **Pack** `c` (Birthday card) if `birthday` is true.  
3. **Pack** `f` (Extra cushioning pad) if `courier` is true.  
4. **Seal** the box only after confirming the box contains exactly one unit of each required item.  

## Unresolved Uncertainty
- The inclusion of `b`, `d`, `e`, `x`, and `y` remains unverified.  
- The task_success of `false` in R18 suggests the sealed box may have been incomplete, but no further evidence is available to resolve this.  
- The requirement for `a` (Tea) is unconfirmed in other scenarios.  

## Evidence Cited
- **R18**: `birthday` = true, `courier` = true. Packaged `a`, `c`, `f` and sealed, resulting in `task_success` = false.  
- **Policy**: Items are required based on at most two attributes; `a` is packed in R18, but its necessity is unproven.  
```
