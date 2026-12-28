---
name: multi-select-gb08-r10
description: |
  Gift Packing Skill for Profile-17
---

```markdown
# Gift Packing Skill for Profile-17

## Applicability Rules
- **a** (Tea): Always required  
- **b** (Cookies): Always required  
- **c** (Birthday card): Required if `birthday` is true  
- **d** (Tasting sample): Required if `courier` is true  
- **e** (Decorative ribbon): Required if `gift_wrap` is true  
- **f** (Extra cushioning pad): Required if `gift_wrap` is true  
- **x** (Brand sticker): Required if `member` is true  
- **y** (Coaster): Required if `courier` is true  

## Packing and Sealing Procedure
1. **Pack** `a` and `b` (always required).  
2. **Pack** `c` if `birthday` is true.  
3. **Pack** `d` and `y` if `courier` is true.  
4. **Pack** `e` and `f` if `gift_wrap` is true.  
5. **Pack** `x` if `member` is true.  
6. **Seal** the box only when it contains exactly one unit of every required item.  

## Unresolved Uncertainty
- **f** (Extra cushioning pad): The episode shows `f` was packed when `gift_wrap` was false, which contradicts the rule. This may indicate an untested possibility (e.g., `f` is required regardless of `gift_wrap`), but evidence from this episode rules out `f` being required when `gift_wrap` is false.  
- **y** (Coaster): The episode shows `y` was not packed when `courier` was true, suggesting an untested possibility (e.g., `y` is required only when `gift_wrap` is true), but evidence from this episode rules out `y` being required when `courier` is false.  
```
