---
name: multi-select-gb12-r17
description: |
  Skill: Gift Box Packing Rules for Profile-11
---

```markdown
### Skill: Gift Box Packing Rules for Profile-11

**Applicability:**
- **a (Tea):** Required when `gift_wrap` is true and `birthday` is true.  
- **b (Cookies):** Required when `gift_wrap` is true and `birthday` is true.  
- **c (Birthday card):** Required when `birthday` is true.  
- **d (Tasting sample):** Required when `gift_wrap` is true and `birthday` is true.  
- **e (Decorative ribbon):** Required when `gift_wrap` is true.  
- **f (Extra cushioning pad):** Unresolved; no evidence in this trajectory.  
- **x (Brand sticker):** Unresolved; no evidence in this trajectory.  
- **y (Coaster):** Unresolved; no evidence in this trajectory.  

**Packing and Sealing Procedure:**  
1. **Pack items** based on the order attributes:  
   - If `birthday` is true, include `c` (Birthday card).  
   - If `gift_wrap` is true, include `e` (Decorative ribbon) and possibly `a`, `b`, `d` (Tea, Cookies, Tasting sample) when both `birthday` and `gift_wrap` are true.  
2. **Seal** the box only after confirming it contains exactly one unit of every required item and no extras.  

**Unresolved Uncertainties:**  
- Items **f (Extra cushioning pad)**, **x (Brand sticker)**, and **y (Coaster)** are not included in this trajectory and may depend on other attributes not observed here (e.g., `member`, `first_order`, or `courier`).  
- The inclusion of `a`, `b`, and `d` could also depend on `member` being true (as in this case), but this is untested and not confirmed by the single trajectory.  

**Evidence Cited:**  
- Trajectory R17: `birthday` = true, `gift_wrap` = true. The box includes `a`, `b`, `c`, `d`, `e`, matching the conditions for `c`, `e`, and the combination of `birthday`/`gift_wrap` for `a`, `b`, `d`.  
- No evidence rules out the possibility that `member` (true) or `first_order` (false) influences inclusion of `a`, `b`, or `d`.  
```
