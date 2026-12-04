---
name: multi-select-gb07-r02
description: |
  Gift-Packing Skill for Profile-11
---

### Gift-Packing Skill for Profile-11

#### Applicability Rules  
- **c (Birthday card)**: Required when `birthday` is true.  
  - Observed in R02: `birthday` = true → item `c` is included.  
- **e (Decorative ribbon)**: Required when `gift_wrap` is true.  
  - Observed in R02: `gift_wrap` = true → item `e` is included.  

#### Unresolved Cases  
- **a (Tea), b (Cookies), d (Tasting sample)**: Presence in R02 (successful task) does not establish a definitive rule. These items may be required under other attribute combinations (e.g., `member` = true, `first_order` = false) or could be part of default inclusions. No constraints from this single example.  

#### Packing Procedure  
1. Pack `c` (Birthday card) if `birthday` = true.  
2. Pack `e` (Decorative ribbon) if `gift_wrap` = true.  
3. Include other items (e.g., `a`, `b`, `d`) based on unresolved conditions.  
4. Seal the box when all required items are included.  

#### Notes  
- No evidence rules out other possibilities for `a`, `b`, or `d`.  
- This rule set applies only to the observed profile (`birthday` = true, `gift_wrap` = true).  
- Trajectory R02 confirms `c` and `e` as required under these conditions.  

---  
*Based on R02: task_success = true, box = [a, d, e, b, c].*
