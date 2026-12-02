---
name: multi-select-gb01-r19
description: |
  Skill: Gift Box Packing Rules for Profile-03
---

### Skill: Gift Box Packing Rules for Profile-03  

#### Applicability Rules  
- **Item c (Birthday card):** Required **if** `birthday` is true.  
  - **Evidence:** Trajectory R19 includes `c` when `birthday: true`.  
  - **Ruled out:** No evidence for `c` being excluded when `birthday: true`.  
- **Item f (Extra cushioning pad):** Possibly required **if** `first_order` is false and `member` is true.  
  - **Evidence:** Trajectory R19 includes `f` with `first_order: false` and `member: true`.  
  - **Untested:** Could depend on other attributes (e.g., `courier`) or be always included.  
- **Items a (Tea), b (Cookies):** Possibly required **if** `member` is true.  
  - **Evidence:** Trajectory R19 includes `a` and `b` with `member: true`.  
  - **Untested:** Could depend on `first_order` or other attributes.  
- **Item e (Decorative ribbon):** Required **if** `gift_wrap` is true.  
  - **Ruled out:** Not included in R19 (`gift_wrap: false`), but absence alone does not confirm exclusion.  
- **Items x (Brand sticker), y (Coaster):** No evidence for inclusion or exclusion.  
  - **Unresolved:** Conditions depend on unobserved attributes or untested rules.  

#### Packing & Sealing Procedure  
1. **Pack `c`** if `birthday` is true.  
2. **Pack `f`** if `first_order` is false and `member` is true.  
3. **Pack `a` and `b`** if `member` is true (untested, but observed in R19).  
4. **Avoid `e`** if `gift_wrap` is false (observed in R19).  
5. **Seal** only when the box contains exactly the required items (no extras, no omissions).  

#### Unresolved Cases  
- **Item f:** Could depend on `courier` or other attributes not tested in R19.  
- **Items a, b, x, y:** Conditions not fully determined by this single example.  
- **Task failure in R19:** Could result from missing items (e.g., `e` if `gift_wrap` were true) or extra items (e.g., `d` or `y`).  

#### Cited Evidence  
- **Trajectory R19:** `birthday: true` → `c` included; `gift_wrap: false` → `e` excluded; `member: true` and `first_order: false` → `f`, `a`, `b` included.  
- **No conflicting examples** to rule out alternative conditions for other items.
