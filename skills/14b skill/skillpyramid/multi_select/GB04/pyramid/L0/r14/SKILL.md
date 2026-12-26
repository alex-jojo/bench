---
name: multi-select-gb04-r14
description: |
  Gift-Packing Skill for Profile-13
---

### Gift-Packing Skill for Profile-13

#### Item Inclusion Rules  
- **`c` (Birthday card)**: Always required when `birthday` is true (observed in R14).  
- **`e` (Decorative ribbon)**: Always required when `gift_wrap` is true (observed in R14).  
- **`a` (Tea)** and **`b` (Cookies)**: Present in this successful box under conditions `birthday=true`, `first_order=true`, and `gift_wrap=true`. Their inclusion may depend on combinations of these attributes, but no definitive rule is confirmed (unresolved).  
- **Other items (`d`, `f`, `x`, `y`)**: Not included in this successful box, but their exclusion cannot rule out future requirements under different attribute combinations (untested).  

#### Procedure  
1. Pack `c` (Birthday card) if `birthday` is true.  
2. Pack `e` (Decorative ribbon) if `gift_wrap` is true.  
3. Pack `a` (Tea) and `b` (Cookies) if `first_order` and `birthday` are true (tentative, based on R14).  
4. Seal the box after packing exactly one unit of each required item.  

#### Uncertainties  
- The inclusion of `a` and `b` may depend on untested attribute combinations (e.g., `first_order` alone or with other flags).  
- No evidence confirms whether `d`, `f`, `x`, or `y` are ever required under any conditions.  

**Cited Trajectory**: R14 (successful box: `["b", "a", "e", "c"]`).
