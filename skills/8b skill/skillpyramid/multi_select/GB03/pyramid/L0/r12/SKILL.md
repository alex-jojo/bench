---
name: multi-select-gb03-r12
description: |
  Skill: Gift Box Packing Rules (Provisional)
---

### Skill: Gift Box Packing Rules (Provisional)  
**Applicability and Conditions:**  
- **Item `a` (Tea):** Required if `gift_wrap` is true **and** `member` is true.  
- **Item `b` (Cookies):** Required if `gift_wrap` is true **and** `member` is true.  
- **Item `d` (Tasting sample):** Required if `first_order` is true.  
- **Item `e` (Decorative ribbon):** Required if `gift_wrap` is true.  
- **Item `c` (Birthday card):** Not included in this case (birthday is false). May require `birthday` being true.  
- **Items `f`, `x`, `y`:** No evidence in this trajectory; conditions remain unresolved.  

**Procedure:**  
1. Pack `a` and `b` if `gift_wrap` and `member` are true.  
2. Pack `d` if `first_order` is true.  
3. Pack `e` if `gift_wrap` is true.  
4. Seal only after confirming all required items are included (no extras).  

**Unresolved Uncertainty:**  
- The role of `member` in requiring `a`/`b` is untested; could be solely `gift_wrap`.  
- `c` (Birthday card) may depend on `birthday`, but no examples with `birthday` = true are provided.  
- `f`, `x`, and `y` have no established conditions in this dataset.  

**Cited Evidence:**  
- Trajectory `R12`: `gift_wrap` = true, `first_order` = true, `member` = true, and the box contains `a`, `b`, `d`, `e`.  
- No conflicting examples in this dataset.  

**Notes:**  
- This skill is provisional and applies only to the observed conditions in `R12`.  
- Alternative explanations (e.g., `a`/`b` requiring `gift_wrap` alone) remain possible.
