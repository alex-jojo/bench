---
name: multi-select-gb07-r14
description: |
  Provisional Skill for Gift Box Packing
---

### Provisional Skill for Gift Box Packing

#### Applicability Rules
- **a (Tea)**: Required.  
  - Observed in R14 (first pack rewarded: +1).  
  - No evidence of exclusion in this profile.  
  - *Uncertainty*: No alternative profiles to confirm "always required."

- **b (Cookies)**: Required.  
  - Observed in R14 (first pack rewarded: +1).  
  - No evidence of exclusion in this profile.  
  - *Uncertainty*: No alternative profiles to confirm "always required."

- **e (Decorative ribbon)**: Required when **gift_wrap** is true.  
  - Observed in R14 (first pack rewarded: +1).  
  - Matches the profile's **gift_wrap = true**.  
  - *Uncertainty*: No evidence for other conditions (e.g., courier delivery).

- **y (Coaster)**: Never required.  
  - Observed in R14 (first pack unrewarded: +0).  
  - Task failure in R14 suggests inclusion of y was incorrect.  
  - *Uncertainty*: No evidence for exceptions (e.g., member-only profiles).

- **c (Birthday card)**: Unresolved.  
  - Not present in R14 (profile: **birthday = false**).  
  - No evidence for inclusion/exclusion conditions.

- **d (Tasting sample)**: Unresolved.  
  - Not mentioned in R14.  
  - No evidence for inclusion/exclusion conditions.

- **f (Extra cushioning pad)**: Unresolved.  
  - Not mentioned in R14.  
  - No evidence for inclusion/exclusion conditions.

- **x (Brand sticker)**: Unresolved.  
  - Not present in R14 (profile: **first_order = true**, **member = true**).  
  - No evidence for inclusion/exclusion conditions.

#### Packing and Sealing Procedure
1. Pack **a (Tea)** and **b (Cookies)** first (rewarded steps).  
2. If **gift_wrap = true**, pack **e (Decorative ribbon)**.  
3. Avoid packing **y (Coaster)**.  
4. Seal the box only when it contains exactly one unit of required items.  

#### Unresolved Uncertainty
- **x (Brand sticker)** and **c (Birthday card)**: No data to confirm inclusion rules.  
- **d (Tasting sample)** and **f (Extra cushioning pad)**: No observed use in this profile.  

#### Cited Trajectory
- **R14**: Task failure due to inclusion of **y** (unrewarded step) and absence of **x** (untested possibility).
