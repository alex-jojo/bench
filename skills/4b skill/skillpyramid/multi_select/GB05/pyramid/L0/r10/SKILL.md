---
name: multi-select-gb05-r10
description: |
  Skill: Gift Box Packing Policy for Profile-18
---

```markdown
### Skill: Gift Box Packing Policy for Profile-18

**Applicability:**
- **a (Tea):** Always required.  
- **b (Cookies):** Always required.  
- **c (Birthday card):** Never required.  
- **d (Tasting sample):** Never required.  
- **e (Decorative ribbon):** Never required.  
- **f (Extra cushioning pad):** Never required.  
- **x (Brand sticker):** Required when `member` is true.  
- **y (Coaster):** Required when `courier` is true.  

**Packing and Sealing Procedure:**  
1. **Pack `a` and `b`** regardless of order attributes (always included).  
2. **Pack `x`** if the customer is a store member (`member` is true).  
3. **Pack `y`** if delivery is courier (`courier` is true).  
4. **Do not pack `c`, `d`, `e`, `f`, or `x`** unless explicitly required by the policy.  
5. **Seal** only after confirming the box contains exactly one unit of each required item (no extras).  

**Unresolved Uncertainty:**  
- The inclusion of `x` (brand sticker) when `member` is true may depend on additional context not captured in the record.  
- The requirement for `y` (coaster) when `courier` is true is inferred from the record but may vary in other scenarios.  
- The policy for `a` and `b` as always required is based on the single record, and may not hold universally.  
```
