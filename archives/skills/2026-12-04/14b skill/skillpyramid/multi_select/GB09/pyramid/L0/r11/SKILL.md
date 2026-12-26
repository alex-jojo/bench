---
name: multi-select-gb09-r11
description: |
  Provisional Gift-Packing Skill for Profile-30
---

### Provisional Gift-Packing Skill for Profile-30

**Applicability Rules (Provisional):**  
- **y (Coaster):** Possibly required when gift_wrap is true (observed in R11).  
- **b (Cookies):** Included in this case (first_order: true, member: true), but no definitive rule established.  
- **f (Extra cushioning pad):** Likely required for courier delivery (courier: true in R11).  
- **e (Decorative ribbon):** Possibly required for gift_wrap (true in R11).  
- **d (Tasting sample):** Present here, but no clear condition (untested possibility).  
- **a (Tea):** Included in this case, but its necessity is unresolved (could be an error).  
- **c (Birthday card):** Not included (birthday: false), consistent with no rule requiring it here.  
- **x (Brand sticker):** Not included; untested possibility (may be required for member: true or other conditions).  

**Packing Procedure:**  
1. Pack y (Coaster) if gift_wrap is true.  
2. Pack f (Extra cushioning pad) if courier is true.  
3. Pack e (Decorative ribbon) if gift_wrap is true.  
4. Pack b (Cookies) and d (Tasting sample) for first_order: true (tentative).  
5. Avoid unneeded items (e.g., a, x) unless confirmed by additional data.  

**Unresolved Uncertainties:**  
- **a (Tea):** Observed in R11 but may be an error (task_success: false).  
- **x (Brand sticker):** Not included here; its required conditions (e.g., member: true) are untested.  
- **d (Tasting sample):** No clear rule links it to any attribute.  

**Observation Constraints:**  
- R11 (task_success: false) shows that the box included y, b, f, e, d, a, but the correct configuration remains unresolved.  
- No alternative trajectories are available to confirm or refute these provisional rules.  

**Note:** This skill is based on a single episode and cannot establish definitive "always" or "never" rules. Further data is required to resolve ambiguities.
