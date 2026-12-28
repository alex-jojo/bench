---
name: multi-select-gb05-r04
description: |
  Skill: Birthday and Courier-Driven Packing
---

```markdown
### Skill: Birthday and Courier-Driven Packing

**Applicability:**
- **c (Birthday card):** Required when `birthday` is true.  
- **e (Decorative ribbon):** Required when `courier` is true.  
- **b (Cookies):** Required when `birthday` is true (untested possibility; evidence only confirms inclusion in this case).  
- **a (Tea):** Required when `birthday` is true (untested possibility; evidence only confirms inclusion in this case).  

**Packing and Sealing Procedure:**  
1. **Pack** `c` (Birthday card) if `birthday` is true.  
2. **Pack** `e` (Decorative ribbon) if `courier` is true.  
3. **Pack** `b` (Cookies) and `a` (Tea) if `birthday` is true (untested; evidence only confirms inclusion in this case).  
4. **Seal** the box only after all required items are packed, ensuring no extras.  

**Unresolved Uncertainty:**  
- **d (Tasting sample), f (Extra cushioning pad), x (Brand sticker), y (Coaster):** Not required in this case. No evidence confirms or rules out their inclusion based on order attributes.  
- **b (Cookies) and a (Tea):** Their inclusion may depend on other unobserved attributes (e.g., `member`, `first_order`).  

**Citations:**  
- **R04, step 4:** `c` (Birthday card) is packed when `birthday` is true.  
- **R04, step 5:** `e` (Decorative ribbon) is packed when `courier` is true.  
- **R04, steps 1–3:** `a`, `b`, and `e` are packed in this case, but no other trajectories confirm their inclusion rules.  
```
