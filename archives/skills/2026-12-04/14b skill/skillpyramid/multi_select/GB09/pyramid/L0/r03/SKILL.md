---
name: multi-select-gb09-r03
description: |
  Skill: Gift Box Packing for Profile-25
---

### Skill: Gift Box Packing for Profile-25

#### Inclusion Conditions
- **`c` (Birthday card)**: Required when `birthday` is true.  
  *Evidence*: Included in R03 where `birthday: true`.  
- **`f` (Extra cushioning pad)**: Required when `courier` is true.  
  *Evidence*: Included in R03 where `courier: true`.  
- **`a` (Tea)** and **`b` (Cookies)**: Possibly required when `gift_wrap` is true.  
  *Evidence*: Included in R03 where `gift_wrap: true`.  
  *Uncertainty*: No alternative examples to confirm this dependency.  

#### Procedure
1. Pack `c` (Birthday card) if `birthday` is true.  
2. Pack `f` (Extra cushioning pad) if `courier` is true.  
3. Pack `a` (Tea) and `b` (Cookies) if `gift_wrap` is true.  
4. Seal the box when all required items are packed.  

#### Unresolved Uncertainty
- **`a` and `b`**: Their inclusion might depend on other attributes (e.g., `first_order` or `member`) not tested in R03.  
- **Other items**: No evidence rules out `d`, `e`, `x`, or `y` in this profile.  

#### Cited Trajectory
- **R03**: Task success with box contents `["a", "c", "f", "b"]` under `birthday: true`, `gift_wrap: true`, `courier: true`.
