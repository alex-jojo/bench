---
name: multi-select-gb08-r05
description: |
  Skill: Birthday Gift Packing
---

```markdown
### Skill: Birthday Gift Packing

**Applicability:**
- **a (Tea):** Always required.  
- **b (Cookies):** Always required.  
- **c (Birthday card):** Required when `birthday` is true.  
- **d (Tasting sample):** Never required.  
- **e (Decorative ribbon):** Never required.  
- **f (Extra cushioning pad):** Never required.  
- **x (Brand sticker):** Never required.  
- **y (Coaster):** Never required.  

**Packing and Sealing Procedure:**  
1. **Pack `a` (Tea)** and **`b` (Cookies)** regardless of order attributes.  
2. **If `birthday` is true**, pack **`c` (Birthday card)**.  
3. **Seal** the box only when it contains exactly one unit of each required item (a, b, and c if applicable) and no others.  

**Unresolved Uncertainty:**  
- The inclusion of `e` (Decorative ribbon) in some boxes may depend on unobserved attributes (e.g., gift wrap, even though `gift_wrap` is false here).  
- The policy for `f` (Extra cushioning pad) remains unclear, as it was packed in some cases but not required based on the given attributes.  
```
