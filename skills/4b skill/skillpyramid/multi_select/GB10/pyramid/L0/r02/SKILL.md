---
name: multi-select-gb10-r02
description: |
  Skill: Gift Packing Based on Order Attributes
---

```markdown
### Skill: Gift Packing Based on Order Attributes

**Applicability:**
- **a (Tea):** Required if `member` is true.  
- **b (Cookies):** Required if `first_order` is false.  
- **d (Tasting sample):** Required if `courier` is false.  
- **c (Birthday card):** Not required because `birthday` is false.  
- **e (Decorative ribbon):** Unresolved; no evidence in this trajectory.  
- **f (Extra cushioning pad):** Unresolved; no evidence in this trajectory.  
- **x (Brand sticker):** Unresolved; no evidence in this trajectory.  
- **y (Coaster):** Not required when `gift_wrap` is false (this trajectory confirms it is unneeded here).  

**Packing and Sealing Procedure:**  
1. **Pack** items `a`, `b`, and `d` based on the conditions above.  
2. **Do not pack** `c`, `e`, `f`, `x`, or `y` unless explicitly required by other attributes (e.g., `gift_wrap` true).  
3. **Seal** only when the box contains exactly one unit of each required item and no extras.  

**Unresolved Uncertainty:**  
- Items `e`, `f`, and `x` may depend on untested attributes (e.g., `gift_wrap`, `first_order`, or `member`).  
- The inclusion of `y` is ruled out when `gift_wrap` is false, but this is based on a single trajectory.  
- The requirement for `a`, `b`, and `d` is provisional and may vary in other scenarios.  
```
