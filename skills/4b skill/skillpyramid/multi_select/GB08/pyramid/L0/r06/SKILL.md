---
name: multi-select-gb08-r06
description: |
  Skill: Gift Packing for Birthday with Gift Wrap
---

```markdown
### Skill: Gift Packing for Birthday with Gift Wrap

**Applicability:**
- **a (Tea):** Included when `birthday` is true and `gift_wrap` is true.  
- **b (Cookies):** Included when `birthday` is true and `gift_wrap` is true.  
- **c (Birthday card):** Always required when `birthday` is true.  
- **d (Tasting sample):** Included when `birthday` is true and `gift_wrap` is true.  
- **e (Decorative ribbon):** Always required when `gift_wrap` is true.  
- **f (Extra cushioning pad):** Not required in this profile.  
- **x (Brand sticker):** Not required in this profile.  
- **y (Coaster):** Not required in this profile.  

**Packing and Sealing Procedure:**  
1. **Pack** items `a`, `b`, `c`, `d`, and `e` in any order.  
2. **Seal** the box only when it contains exactly one unit of each required item (`a`, `b`, `c`, `d`, `e`).  

**Unresolved Uncertainty:**  
- The inclusion of `a`, `b`, and `d` may depend on untested factors (e.g., store-specific defaults or other attributes not explicitly tied to the profile).  
- The policy does not explicitly rule out the possibility of including `f`, `x`, or `y` in other profiles with different attribute combinations.  
- The `member` or `first_order` attributes do not directly influence the inclusion of items in this profile.  
```
