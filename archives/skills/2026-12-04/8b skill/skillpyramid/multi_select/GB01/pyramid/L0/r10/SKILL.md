---
name: multi-select-gb01-r10
description: |
  Skill: Gift Box Packing Rules Based on Order Attributes
---

### Skill: Gift Box Packing Rules Based on Order Attributes

**Applicability Rules:**
- **Item c (Birthday card):** Required if `birthday` is true.  
  *Evidence:* Trajectory R10 includes `c` when `birthday` is true.  
- **Item e (Decorative ribbon):** Required if `gift_wrap` is true.  
  *Evidence:* Trajectory R10 includes `e` when `gift_wrap` is true.  
- **Item f (Extra cushioning pad):** Required if `courier` is true.  
  *Evidence:* Trajectory R10 includes `f` when `courier` is true.  
- **Items a (Tea) and b (Cookies):** Possibly required if `gift_wrap` is true.  
  *Unresolved Alternative:* This is an untested possibility. The inclusion of `a` and `b` in R10 coincides with `gift_wrap` being true, but no other trajectories are provided to confirm or refute this.  
- **Items d (Tasting sample), x (Brand sticker), y (Coaster):** Not included in R10 under the given conditions.  
  *Unresolved Alternative:* Their inclusion conditions remain undetermined due to insufficient data.  

**Procedure:**  
1. Pack `e` if `gift_wrap` is true.  
2. Pack `f` if `courier` is true.  
3. Pack `c` if `birthday` is true.  
4. Pack `a` and `b` only if `gift_wrap` is true (untested hypothesis).  
5. Seal the box after confirming all required items are included and no extras are present.  

**Unresolved Uncertainty:**  
- The inclusion of `a` and `b` under `gift_wrap` is speculative.  
- Conditions for `d`, `x`, and `y` are not established.  
- A single example (R10) cannot confirm universal rules for `a` and `b`.  

**Citations:**  
- Trajectory R10: `birthday` = true, `gift_wrap` = true, `courier` = true.  
- Final box includes `e`, `f`, `c`, `a`, and `b` under these conditions.
