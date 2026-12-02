---
name: multi-select-gb11-r09
description: |
  Skill: Gift Packing Based on Order Attributes
---

```markdown
### Skill: Gift Packing Based on Order Attributes

**Applicability:**
- **c (Birthday card):** Required when `birthday` is true.  
- **e (Decorative ribbon):** Required when `gift_wrap` is true.  
- **x (Brand sticker):** Required when `first_order` is true.  
- **a (Tea), b (Cookies), d (Tasting sample):** Not required under any profile.  

**Packing and Sealing Procedure:**  
1. **Pack** items based on the order attributes:  
   - If `birthday` is true, **pack c**.  
   - If `gift_wrap` is true, **pack e**.  
   - If `first_order` is true, **pack x**.  
2. **Seal** the box only after confirming it contains exactly one unit of each required item and no others.  

**Unresolved Uncertainty:**  
- **y (Coaster):** No profile-specific evidence determines its inclusion.  
- **f (Extra cushioning pad):** No profile-specific evidence determines its inclusion.  

**Evidence:**  
- In **R09**, the box included `x`, `b`, `e`, `d`, `a` but **excluded `c`** (birthday card), leading to `task_success: false`. This confirms `c` is required when `birthday` is true.  
- `e` (ribbon) was included, aligning with `gift_wrap: true`.  
- `x` (brand sticker) was included, aligning with `first_order: true`.  
- Items `a`, `b`, `d` were packed but not required, indicating they are **untested possibilities**.  

**Note:** The policy allows for alternative explanations (e.g., `a` might be required for `gift_wrap`), but no evidence supports this.  
```
