---
name: multi-select-gb10-r04
description: |
  Skill: Gift Packing for First Order with Gift Wrap
---

```markdown
### Skill: Gift Packing for First Order with Gift Wrap
**Applicability:**
- **a (Tea):** Required when `gift_wrap` is true and `first_order` is true.  
- **b (Cookies):** Required when `gift_wrap` is true and `first_order` is true.  
- **f (Extra cushioning pad):** Required when `gift_wrap` is true and `first_order` is true.  
- **c (Birthday card):** Not required in this case (birthday is false).  
- **d (Tasting sample):** Not required in this case (no evidence of relevance to attributes).  
- **e (Decorative ribbon):** Not required in this case (no evidence of relevance to attributes).  
- **x (Brand sticker):** Not required in this case (no evidence of relevance to attributes).  
- **y (Coaster):** Not required in this case (no evidence of relevance to attributes).  

**Packing and Sealing Procedure:**  
1. **Pack** items `a`, `b`, and `f` if `gift_wrap` is true and `first_order` is true.  
2. **Seal** the box only when it contains exactly one unit of each required item and no others.  

**Unresolved Uncertainty:**  
- The inclusion of `e` (decorative ribbon) or `y` (coaster) may depend on untested conditions (e.g., `birthday` or `member` attributes).  
- The necessity of `d` (tasting sample) or `x` (brand sticker) is not confirmed by this trajectory.  
```
