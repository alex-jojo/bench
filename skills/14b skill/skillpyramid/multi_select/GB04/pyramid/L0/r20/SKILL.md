---
name: multi-select-gb04-r20
description: |
  Gift-Packing Skill (Provisional)
---

### Gift-Packing Skill (Provisional)

#### Item Inclusion Conditions
- **c (Birthday card)**: Required if `birthday` is true.  
  *Evidence*: In R20, `birthday` was true, and item `c` was packed. No other conditions observed for this item.  
- **f (Extra cushioning pad)**: Required if `courier` is true.  
  *Evidence*: In R20, `courier` was true, and item `f` was packed.  
- **a (Tea)** and **b (Cookies)**: Possibly required if `gift_wrap` is true.  
  *Evidence*: In R20, `gift_wrap` was true, and both `a` and `b` were packed. However, this is untested—no other trajectories confirm or refute this link.  
- **e (Decorative ribbon)**, **d (Tasting sample)**, **x (Brand sticker)**, **y (Coaster)**: No evidence of inclusion in this profile.  
  *Observation*: These items were not packed in R20, and no other conditions (e.g., `member`, `first_order`) were active to suggest their inclusion.

#### Packing and Sealing Procedure
1. Pack **f** (cushioning) if `courier` is true.  
2. Pack **c** (birthday card) if `birthday` is true.  
3. Pack **a** (tea) and **b** (cookies) if `gift_wrap` is true.  
4. Seal the box only after all required items are packed.  

#### Unresolved Uncertainty
- **a** and **b** may depend on `gift_wrap`, but this is unconfirmed. Alternative explanations (e.g., default inclusion for gift-wrapped boxes) remain possible.  
- No evidence links `member` or `first_order` to any item in this profile.  

#### Cited Trajectory
- **R20**: Confirmed inclusion of `c`, `f`, `a`, and `b` under conditions `birthday: true`, `courier: true`, and `gift_wrap: true`.
