---
name: multi-select-gb07-r14
description: |
  Skill: Gift Box Packing Rules for Profile-14
---

```markdown
### Skill: Gift Box Packing Rules for Profile-14

**Applicability:**
- **a (Tea):** Required if `first_order` and `member` are true.  
- **b (Cookies):** Required if `first_order` and `member` are true.  
- **e (Decorative ribbon):** Required if `gift_wrap` is true.  
- **f (Extra cushioning pad):** Required if `gift_wrap` is true.  
- **x (Brand sticker):** Required if `member` is true.  
- **y (Coaster):** Not required in this profile (untested possibility).  
- **c (Birthday card):** Never required if `birthday` is false.  
- **d (Tasting sample):** Never required (evidence rules this out).  

**Packing Procedure:**  
1. Pack `a`, `b`, `e`, `f`, and `x` based on their conditions.  
2. Avoid packing `y` (coaster) when `gift_wrap` is true.  

**Sealing Procedure:**  
- Seal only after confirming the box contains exactly one unit of each required item (no extras).  

**Unresolved Uncertainty:**  
- The inclusion of `y` (coaster) in this profile is untested. While `gift_wrap` is true, the evidence does not confirm its necessity.  
- Whether `d` (Tasting sample) is required remains unconfirmed.  
```
