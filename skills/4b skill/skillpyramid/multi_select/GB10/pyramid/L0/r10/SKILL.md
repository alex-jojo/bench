---
name: multi-select-gb10-r10
description: |
  Skill: Gift Packing for First Order with Gift Wrap
---

```markdown
### Skill: Gift Packing for First Order with Gift Wrap
**Applicability:**
- **a (Tea):** Required when `first_order` is true and `gift_wrap` is true.  
- **b (Cookies):** Required when `gift_wrap` is true.  
- **f (Extra cushioning pad):** Required when `first_order` is true.  
- **c (Birthday card):** Never required (birthday is false).  
- **d (Tasting sample):** Never required (no attribute links).  
- **e (Decorative ribbon):** Unresolved (not packed in this case, but not ruled out).  
- **x (Brand sticker):** Unresolved (not packed, but not ruled out).  
- **y (Coaster):** Unresolved (not packed, but not ruled out).  

**Packing and Sealing Procedure:**  
1. **Pack** items `a`, `b`, and `f` if `first_order` is true and `gift_wrap` is true.  
2. **Seal** the box only after confirming exactly one unit of each required item is present.  

**Unresolved Uncertainty:**  
- The inclusion of `e`, `x`, or `y` is not determined by this trajectory. These items may be required under other conditions not tested here.  
- The policy may vary for non-first orders or non-gift-wrapped items, which are not explored in this record.  
```
