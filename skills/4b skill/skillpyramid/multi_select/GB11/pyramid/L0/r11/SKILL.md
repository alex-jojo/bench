---
name: multi-select-gb11-r11
description: |
  Gift Packing Skill for Profile-09
---

```markdown
# Gift Packing Skill for Profile-09

## Applicability
- **c (Birthday card)**: Required when `birthday` is true.  
- **e (Decorative ribbon)**: Required when `gift_wrap` is true.  
- **a (Tea)**: Not required by attributes; included in this case but untested.  
- **b (Cookies)**: Not required by attributes; included in this case but untested.  
- **d (Tasting sample)**: Never required.  
- **f (Extra cushioning pad)**: Never required.  
- **x (Brand sticker)**: Never required.  
- **y (Coaster)**: Never required.  

## Packing and Sealing Procedure
1. **Pack** `c` (Birthday card) if `birthday` is true.  
2. **Pack** `e` (Decorative ribbon) if `gift_wrap` is true.  
3. **Pack** other items only if explicitly required by attributes or untested possibilities.  
4. **Seal** the box only when it contains exactly one unit of every required item and no others.  

## Unresolved Uncertainty
- **a (Tea)** and **b (Cookies)**: Their inclusion in this case does not confirm a rule. They may be optional or tied to untested factors (e.g., store-specific policies not aligned with attributes).  
- **d, f, x, y**: No evidence supports their inclusion, but they are not required by the observed attributes.  

## Evidence Cited
- **R11**: Successful sealing with `c`, `b`, `e`, `a` when `birthday`=true and `gift_wrap`=true.  
- **R11**: No evidence confirms `a` or `b` as required by attributes.  
- **R11**: `d`, `f`, `x`, `y` are absent from the sealed box, ruling them out as required.  
```
