---
name: multi-select-gb05-r11
description: |
  Gift-Packing Skill for Profile-09
---

### Gift-Packing Skill for Profile-09

#### Applicability Rules
- **c (Birthday card)**: Required when `birthday` is **true**.  
  *Evidence*: In R11, `birthday: true` and item `c` was packed. No other attributes directly link to `c` in this example.  

- **e (Decorative ribbon)**: Required when `gift_wrap` is **true**.  
  *Evidence*: In R11, `gift_wrap: true` and item `e` was packed.  

- **a (Tea) and b (Cookies)**: Observed in this successful attempt but **no direct attribute link** is confirmed.  
  *Uncertainty*: Their inclusion may depend on untested combinations (e.g., `birthday` and `gift_wrap` both true) or other unobserved rules.  

- **d, f, x, y**: Not included in the successful box. No evidence of requirement under any tested attributes.  

#### Procedure
1. Pack `c` if `birthday: true`.  
2. Pack `e` if `gift_wrap: true`.  
3. Pack `a` and `b` (if required; unresolved).  
4. Seal the box after all required items are packed.  

#### Unresolved Cases
- **a (Tea) and b (Cookies)**: Their inclusion in R11 may be coincidental, part of a hidden rule (e.g., `birthday` + `gift_wrap`), or a default. No constraints from failed attempts are available to clarify.  
- **Other items**: No evidence of inclusion or exclusion for `d`, `f`, `x`, or `y` in this profile.  

*Cite*: Trajectory R11 (steps 1–5). No conflicting examples provided.
