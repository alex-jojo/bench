---
name: multi-select-gb05-r15
description: |
  Skill: Gift Packing for Order Attributes
---

```markdown
### Skill: Gift Packing for Order Attributes
**Applicability:**
- **a (Tea):** Required if `first_order` is true.  
- **b (Cookies):** Required if `first_order` is true.  
- **d (Tasting sample):** Required if `courier` is true.  
- **x (Brand sticker):** Required if `member` is true.  
- **c (Birthday card):** Never required (birthday is false).  
- **e (Decorative ribbon):** Untested possibility (may be required for `courier` or `member`).  
- **f (Extra cushioning pad):** Never required (no attribute links).  
- **y (Coaster):** Never required (no attribute links).  

**Packing and Sealing Procedure:**  
1. Pack `a`, `b`, `d`, and `x` based on `first_order`, `courier`, and `member` attributes.  
2. Seal only after confirming the box contains exactly one unit of each required item and no extras.  

**Unresolved Uncertainty:**  
- **e (Decorative ribbon):** The evidence does not confirm its inclusion in this profile. It may be required for `courier` delivery, but the single episode shows it was not packed.  
- **x (Brand sticker):** While packed in this case, the task failed, suggesting it may not be required here despite `member` being true.  

**Key Constraints:**  
- **c, f, y:** Never included (no attribute conditions).  
- **e:** Untested; evidence rules out its inclusion in this profile but does not confirm it is never required.  
- **x:** Pack if `member` is true, but its inclusion here may be an error.  
```
