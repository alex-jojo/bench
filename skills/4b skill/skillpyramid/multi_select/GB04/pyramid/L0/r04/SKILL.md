---
name: multi-select-gb04-r04
description: |
  Skill: Gift Packing Policy for Profile-24
---

```markdown
### Skill: Gift Packing Policy for Profile-24

**Applicability:**
- **a (Tea):** Required when `gift_wrap` is true.  
- **b (Cookies):** Required when `gift_wrap` is true.  
- **c (Birthday card):** Required when `birthday` is true.  
- **f (Extra cushioning pad):** Required when `courier` is true.  

**Packing and Sealing Procedure:**  
1. **Pack `a`** if `gift_wrap` is true.  
2. **Pack `b`** if `gift_wrap` is true.  
3. **Pack `f`** if `courier` is true.  
4. **Do not pack `c`, `d`, `e`, `x`, or `y`** unless other conditions (e.g., `birthday`, `member`, or `first_order`) are explicitly true.  

**Unresolved Uncertainty:**  
- **`e` (Decorative ribbon)** and **`x` (Brand sticker)** may be required in other scenarios (e.g., `member` is true) but are not included in this profile.  
- **`d` (Tasting sample)** and **`y` (Coaster)** are not required in this case but may depend on untested attributes.  

**Seal** only when the box contains exactly one unit of each required item (a, b, f) and no others.  
```
