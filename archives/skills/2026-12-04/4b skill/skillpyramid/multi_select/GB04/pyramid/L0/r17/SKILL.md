---
name: multi-select-gb04-r17
description: |
  Skill: Gift Box Packing Rules for Profile-30
---

```markdown
### Skill: Gift Box Packing Rules for Profile-30

**Applicability:**
- **a (Tea):** Required if `first_order` is true.  
- **b (Cookies):** Required if `first_order` is true.  
- **c (Birthday card):** Required if `birthday` is true.  
- **d (Tasting sample):** Required if `gift_wrap` is true.  
- **f (Extra cushioning pad):** Required if `courier` is true.  
- **e (Decorative ribbon):** Not required (untested possibility; evidence rules out in this case).  
- **x (Brand sticker):** Not required (untested possibility; evidence rules out in this case).  
- **y (Coaster):** Not required (untested possibility; evidence rules out in this case).  

**Packing and Sealing Procedure:**  
1. **Pack items** based on the above rules.  
2. **Seal** the box only when it contains exactly one unit of each required item and no others.  

**Unresolved Uncertainty:**  
- The requirement for `gift_wrap` (e.g., `e` or `d`) is not definitively established. In this case, `d` was included, but `e` was not, suggesting `gift_wrap` may not universally require `e`.  
- The role of `member` or `first_order` in non-`a/b` items remains untested.  
- `x` and `y` are not included in this profile, but their inclusion may depend on unobserved attributes.  
```
