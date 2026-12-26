---
name: multi-select-gb02-r09
description: |
  Gift-Packing Skill (Instance-specific)
---

### Gift-Packing Skill (Instance-specific)

#### Inclusion Conditions
- **c (Birthday card)**: Always included when `birthday` is true.  
  *Evidence*: Present in R09 where `birthday=true`.  
- **e (Decorative ribbon)**: Always included when `gift_wrap` is true.  
  *Evidence*: Present in R09 where `gift_wrap=true`.  
- **f (Extra cushioning pad)**: Always included when `courier` is true.  
  *Evidence*: Present in R09 where `courier=true`.  

#### Unresolved Cases
- **a (Tea)**: Included in R09 despite no direct attribute link (`birthday=true`, `member=true`, `first_order=false`, `gift_wrap=true`, `courier=true`). No rule can be confirmed.  
- **b (Cookies)**: Included in R09 with no direct attribute link. No rule can be confirmed.  
- **d (Tasting sample), x (Brand sticker), y (Coaster)**: Not included in R09. No evidence for inclusion under any condition.  

#### Procedure
1. Pack `c` if `birthday=true`.  
2. Pack `e` if `gift_wrap=true`.  
3. Pack `f` if `courier=true`.  
4. Pack `a` and `b` if required by unobserved rules (not confirmed here).  
5. Seal when all required items are packed.  

#### Uncertainty
- Cannot confirm rules for `a`, `b`, or exclusion of `d`, `x`, `y` due to limited data. Alternative explanations exist.  

*Cited Trajectory*: R09 (task_id: profile-27).
