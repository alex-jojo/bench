---
name: multi-select-gb01-r09
description: |
  Skill: Gift Packing Rules for Profile-12
---

### Skill: Gift Packing Rules for Profile-12  
**Applicability:**  
- **a (Tea):** Required when `first_order` is true and `gift_wrap` is true.  
- **b (Cookies):** Required when `first_order` is true and `gift_wrap` is true.  
- **e (Decorative ribbon):** Always required when `gift_wrap` is true.  
- **c (Birthday card):** Untested; may depend on `birthday` (true/false).  
- **d (Tasting sample):** Untested; no evidence for inclusion or exclusion.  
- **f (Extra cushioning pad):** Untested; no evidence for inclusion or exclusion.  
- **x (Brand sticker):** Untested; no evidence for inclusion or exclusion.  
- **y (Coaster):** Untested; no evidence for inclusion or exclusion.  

**Procedure:**  
1. Pack `b` (Cookies) if `first_order` is true and `gift_wrap` is true.  
2. Pack `a` (Tea) if `first_order` is true and `gift_wrap` is true.  
3. Pack `e` (Decorative ribbon) if `gift_wrap` is true.  
4. Seal the box only after confirming all required items are included.  

**Unresolved Uncertainty:**  
- The role of `first_order` in requiring `a` and `b` is inferred from this single example but not confirmed by other trajectories.  
- Items `c`, `d`, `f`, `x`, and `y` lack evidence for inclusion conditions.  
- The absence of `c` (Birthday card) in this case does not rule out its necessity for `birthday` = true.  

**Cited Evidence:**  
- Trajectory R09: `gift_wrap` = true, `first_order` = true, and the sealed box contains `a`, `b`, and `e`.  
- No conflicting trajectories are provided to challenge these rules.
