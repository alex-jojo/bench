---
name: multi-select-gb01-r10
description: |
  Skill: Gift Box Packing Based on Order Attributes
---

```markdown
### Skill: Gift Box Packing Based on Order Attributes

**Applicability:**
- **a (Tea):** Required when `member` is true.  
- **b (Cookies):** Required when `member` is true.  
- **c (Birthday card):** Required when `birthday` is true.  
- **d (Tasting sample):** Never required.  
- **e (Decorative ribbon):** Required when `gift_wrap` is true.  
- **f (Extra cushioning pad):** Required when `courier` is true.  
- **x (Brand sticker):** Never required.  
- **y (Coaster):** Never required.  

**Packing and Sealing Procedure:**  
1. **Pack** items based on the above conditions.  
2. **Seal** the box only when it contains exactly one unit of every required item and no others.  

**Unresolved Uncertainty:**  
- Items **d, x, y** may have alternative conditions not captured by the single example.  
- Items **a, b** could also be required based on `gift_wrap` and `member` (two attributes), but this is not confirmed by the provided data.  
- The inclusion of **a, b** in the example does not definitively establish a rule for all cases.  
```
