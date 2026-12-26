---
name: multi-select-gb02-r12
description: |
  Gift-Packing Skill (Provisional)
---

### Gift-Packing Skill (Provisional)

**Applicability Rules**  
- **a (Tea)**: Required when `first_order` is true (observed in R12, where `first_order: true` and item `a` was packed with reward 1).  
- **b (Cookies)**: Required when `first_order` is true (observed in R12, where `first_order: true` and item `b` was packed with reward 1).  
- **f (Extra cushioning pad)**: Required when `courier` is true (observed in R12, where `courier: true` and item `f` was packed with reward 1).  
- **y (Coaster)**: Not required (observed in R12, where `y` was packed but earned 0 reward, and the final box was invalid).  

**Procedure**  
1. Pack one unit of `a` (Tea) if `first_order` is true.  
2. Pack one unit of `b` (Cookies) if `first_order` is true.  
3. Pack one unit of `f` (Extra cushioning pad) if `courier` is true.  
4. Do not pack `y` (Coaster) under any observed conditions.  
5. Seal the box only when exactly one unit of each required item is present.  

**Unresolved Uncertainty**  
- The rule for `f` (Extra cushioning pad) is inferred from `courier: true` in R12, but this may not be the sole condition. Other attributes (e.g., `gift_wrap`) are untested in this case.  
- No evidence confirms whether `first_order` alone triggers `a` and `b` (other attributes like `member` or `birthday` are untested for these items).  
- The exclusion of `y` is based on a single failed attempt; further data would clarify if `y` is conditionally required (e.g., for `gift_wrap` or `member`).  

**Citations**  
- R12: `first_order: true`, `courier: true`, and successful packing of `a`, `b`, `f` (reward 1 each), but inclusion of `y` (reward 0) caused task failure.
