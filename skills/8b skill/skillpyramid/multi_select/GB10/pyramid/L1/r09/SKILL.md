---
name: multi-select-gb10-r09
description: |
  Skill: Gift Box Packing Rules Based on Order Attributes with Gift Wrap Reuse
---

### Skill: Gift Box Packing Rules Based on Order Attributes with Gift Wrap Reuse

**Applicability Rules:**
- **Item c (Birthday card):** Required **if** `birthday` is true.  
  *Evidence:* In trajectory R09, `birthday` was true, and item `c` was included in the final box.  
- **Item y (Coaster):** **Unconfirmed**. May be required under unspecified conditions.  
  *Uncertainty:* Included in R09 despite `gift_wrap` being false.  
- **Item e (Decorative ribbon):** **Unconfirmed**. May be required under unspecified conditions.  
  *Uncertainty:* Included in R09 despite `gift_wrap` being false.  
- **Items a, b, d, f, x:** **Unconfirmed**. No clear attribute linkage in this example.  

**Procedure:**  
1. **Check** if `gift_wrap` is true.  
   - [reuse skill: pack-a-b-f-for-gift-wrap | when: `gift_wrap` is true | provides: Tea, Cookies, and cushioning pad]  
2. **Pack item c** if `birthday` is true.  
3. **Pack other items** based on unresolved rules (e.g., `member`, `first_order`, `courier`).  
4. **Seal** only when the box contains exactly the required items (confirmed by `task_success`).  

**Unresolved Cases:**  
- **Item y (Coaster):** Could be required for `gift_wrap` (but `gift_wrap` was false in R09).  
- **Item e (Ribbon):** Could be required for `gift_wrap` (but `gift_wrap` was false in R09).  
- **Items d, x:** No evidence links them to attributes in this case.  

**Citations:**  
- Trajectory R09: `birthday` = true, `gift_wrap` = false, and the final box included `c` (correct) but also `y` and `e` (unconfirmed).  
- Task failure suggests the box may have included unnecessary items (e.g., `y`, `e`).  

**Note:** This skill is provisional. Further examples are needed to resolve uncertainties about items `y`, `e`, and others.
