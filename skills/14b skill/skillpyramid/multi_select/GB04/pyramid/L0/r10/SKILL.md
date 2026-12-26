---
name: multi-select-gb04-r10
description: |
  Skill: Gift Box Packing Policy (Profile-12)
---

### Skill: Gift Box Packing Policy (Profile-12)

#### Applicability Rules
- **a (Tea)**: Required when `first_order` is **true**.  
  *Evidence*: Packed in R10 (first_order: true) and earned 1 point.  
- **b (Cookies)**: Required when `first_order` is **true**.  
  *Evidence*: Packed in R10 (first_order: true) and earned 1 point.  
- **e (Decorative ribbon)**: Required when `gift_wrap` is **true**.  
  *Evidence*: Packed in R10 (gift_wrap: true) and earned 1 point.  
- **d (Tasting sample)**: Not required in this case.  
  *Evidence*: Packed in R10 but earned 0 points, indicating it was unneeded.  

#### Procedure
1. Pack **a (Tea)**, **b (Cookies)**, and **e (Decorative ribbon)** if their conditions are met.  
2. Exclude **d (Tasting sample)** unless additional evidence (not observed here) indicates otherwise.  
3. Seal the box only when it contains exactly one unit of all required items (a, b, e) and no others.  

#### Uncertainties
- **Unresolved**: The conditions for other items (c, f, x, y) are not observed in this trajectory.  
- **Alternative explanations**: The inclusion of `a` and `b` might depend on other attributes (e.g., `member` or `courier`), but no conflicting data is available.  
- **Tested constraints**: Including `d` in this profile caused failure, ruling out its requirement here.  

#### Cited Trajectory
- **R10**: Task failed due to inclusion of `d` (Tasting sample) despite earning 0 points for that action.  

> Note: This skill applies to the observed profile (`first_order: true`, `gift_wrap: true`). Other profiles may require different rules.
