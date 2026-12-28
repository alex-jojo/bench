---
name: multi-select-gb06-r13
description: |
  When to use multi-select-gb06-r13.
---

### Skill: Gift Packing for Profile-14

**Applicability:**
- **a (Tea):** Required when `first_order` is true.  
- **b (Cookies):** Required when `gift_wrap` is true.  
- **c (Birthday card):** Never required.  
- **d (Tasting sample):** Required when `gift_wrap` is true.  
- **e (Decorative ribbon):** Required when `gift_wrap` is true.  
- **f (Extra cushioning pad):** Never required.  
- **x (Brand sticker):** Never required.  
- **y (Coaster):** Never required.  

**Packing and Sealing Procedure:**  
1. [reuse skill: attribute-driven-packing | when: first_order is true and gift_wrap is true | provides: packing based on these attributes]  
2. **Seal** the box only after confirming the box contains exactly one unit of each required item and no extras.  

**Unresolved Uncertainty:**  
- The inclusion of `a` (Tea) is based on `first_order` being true, but no other trajectories confirm this rule.  
- The requirement for `b`, `d`, and `e` under `gift_wrap` may not hold universally, as no other trajectories are available for validation.  
- Items `c`, `f`, `x`, and `y` are never included in this profile, but this may not apply to other profiles.
