---
name: multi-select-gb08-r14
description: |
  Gift Box Packing Skill (Provisional)
---

### Gift Box Packing Skill (Provisional)

#### Applicability Rules  
- **a (Tea)**: Required when `first_order` is true.  
  - Observed in R14 (first_order: true) with reward 1. No conflicting evidence.  
- **b (Cookies)**: Required when `first_order` is true.  
  - Observed in R14 (first_order: true) with reward 1. No conflicting evidence.  
- **c (Birthday card)**: Not required when `birthday` is false.  
  - Not present in R14 (birthday: false). No evidence for inclusion.  
- **d (Tasting sample)**: Not required when `first_order` is true.  
  - Packaged in R14 (first_order: true) but earned 0 reward, indicating unneeded.  
- **e (Decorative ribbon)**: Not required when `gift_wrap` is false.  
  - Not present in R14 (gift_wrap: false). No evidence for inclusion.  
- **f (Extra cushioning pad)**: Required when `courier` is true.  
  - Observed in R14 (courier: true) with reward 1. No conflicting evidence.  
- **x (Brand sticker)**: No evidence for inclusion or exclusion.  
  - Not mentioned in R14.  
- **y (Coaster)**: No evidence for inclusion or exclusion.  
  - Not mentioned in R14.  

#### Procedure  
1. Pack **a (Tea)**, **b (Cookies)**, and **f (Extra cushioning pad)** when `first_order` is true and `courier` is true.  
2. Exclude **d (Tasting sample)** when `first_order` is true.  
3. Seal the box only when it contains **a, b, f** (no extras).  

#### Uncertainty  
- **a, b, f**: Rules are provisional; only one trajectory observed.  
- **c, e, x, y**: No evidence for inclusion or exclusion in this case.  
- **d**: Presence in R14 may indicate a rule, but absence of other examples prevents confirmation.  

#### Cited Trajectory  
- **R14**: `first_order: true`, `courier: true`, box = [d, b, a, f], task_success = false.
