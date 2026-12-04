---
name: multi-select-gb11-r14
description: |
  Gift-Packing Skill for Profile-30
---

### Gift-Packing Skill for Profile-30

**Applicability Rules (Provisional):**  
- **Item `e` (Decorative ribbon)** is included when `gift_wrap` is true.  
  - Observed in R14 (successful): `gift_wrap: true` → `e` packed.  
- **Item `d` (Tasting sample)** is included when `first_order` and `member` are both true.  
  - Observed in R14 (successful): `first_order: true`, `member: true` → `d` packed.  
- **Items `a` (Tea)** and **`b` (Cookies)** are included in this case, but their inclusion conditions are unresolved.  
  - No direct attribute correlation is evident from this single example.  
- **Item `c` (Birthday card)** is excluded when `birthday` is false.  
  - Observed in R14: `birthday: false` → `c` not packed.  

**Procedure:**  
1. Pack `e` (Decorative ribbon) if `gift_wrap` is true.  
2. Pack `d` (Tasting sample) if `first_order` and `member` are both true.  
3. Pack `a` (Tea) and `b` (Cookies) as observed in this case, but verify with additional examples.  
4. Seal the box when all required items are included.  

**Unresolved Uncertainty:**  
- The inclusion of `a` (Tea) and `b` (Cookies) lacks attribute-specific evidence.  
- No data confirms or rules out other items (`f`, `x`, `y`) in this profile.  

**Citations:**  
- R14: `gift_wrap: true` → `e` included; `first_order: true`, `member: true` → `d` included.
