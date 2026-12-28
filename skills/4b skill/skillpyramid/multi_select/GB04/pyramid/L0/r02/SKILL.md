---
name: multi-select-gb04-r02
description: |
  Skill: Gift Packing for Non-Birthday Orders with Member Status
---

```markdown
### Skill: Gift Packing for Non-Birthday Orders with Member Status

**Applicability:**
- **a (Tea):** Required when `member` is true.  
- **b (Cookies):** Required when `first_order` is false.  
- **c (Birthday card):** Never required when `birthday` is false.  
- **d (Tasting sample):** Never required.  
- **e (Decorative ribbon):** Never required.  
- **f (Extra cushioning pad):** Required when `gift_wrap` is false.  
- **x (Brand sticker):** Always required.  
- **y (Coaster):** Always required.  

**Packing and Sealing Procedure:**  
1. **Pack** `a`, `b`, `f`, `x`, and `y` based on their applicability.  
2. **Seal** the box only after confirming it contains exactly one unit of each required item and no extras.  

**Unresolved Uncertainty:**  
- **c (Birthday card):** While `birthday` is false, the recorded attempt included it, suggesting ambiguity in policy for non-birthday orders.  
- **d (Tasting sample):** No evidence directly links it to order attributes, so its exclusion remains unverified.  
```
