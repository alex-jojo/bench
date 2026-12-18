---
name: multi-select-gb08-r08
description: |
  Skill: Gift Box Packing Rules
---

### Skill: Gift Box Packing Rules  
**Applicability:**  
- **a (Tea):** Required if `first_order` is true.  
- **b (Cookies):** Required if `member` is true.  
- **f (Extra cushioning pad):** Required if `courier` is true.  
- **e (Decorative ribbon):** Required if `gift_wrap` is true.  
- **c (Birthday card):** Required if `birthday` is true.  
- **y (Coaster):** Not required (evidence rules out inclusion in this case).  

**Procedure:**  
1. Pack `a` if `first_order` is true.  
2. Pack `b` if `member` is true.  
3. Pack `f` if `courier` is true.  
4. Pack `e` if `gift_wrap` is true.  
5. Pack `c` if `birthday` is true.  
6. Seal only after confirming all required items are included and no extras (e.g., `y`) are present.  

**Unresolved Uncertainty:**  
- **y (Coaster):** Packed in this episode but earned no reward, suggesting it is unneeded. However, this single example cannot establish a definitive "never" rule. Other profiles might require `y` under different conditions.  
- **e (Ribbon):** Not included in this episode despite `gift_wrap` being true, but the task failed. This could indicate an oversight or a rule requiring `e` for `gift_wrap`, though evidence is inconclusive.  

**Cited Evidence:**  
- Trajectory R08: `gift_wrap` was true, but `e` was not packed, leading to a failed task.  
- `y` was packed but earned 0 reward, confirming it is unneeded in this profile.  

**Note:** This skill is provisional and must be validated against additional trajectories.
