---
name: multi-select-gb09-r04
description: |
  Gift Packing Skill for Profile-01
---

### Gift Packing Skill for Profile-01

#### Item Inclusion Conditions
- **c (Birthday card)**: Included when `birthday` is true.  
  *Observation*: Packed in R04 where `birthday: true`.  
  *Evidence*: Confirmed by successful pack step (reward 0, but no rejection).

- **a (Tea), b (Cookies), d (Tasting sample), x (Brand sticker), e (Decorative ribbon)**:  
  *Unresolved*.  
  *Observation*: All were packed in R04, but the final box was invalid (`task_success: false`).  
  *Uncertainty*: Cannot confirm requirement or exclusion based on a single failed attempt.  

- **f (Extra cushioning pad), y (Coaster)**:  
  *Unresolved*.  
  *Observation*: Not packed in R04.  
  *Uncertainty*: No evidence for inclusion or exclusion under these conditions.

#### Procedure
1. Pack **c (Birthday card)** if `birthday: true`.  
2. Avoid overpacking: Do not assume standard items (e.g., a, b) are always required.  
3. Seal only when the box contains **exactly one unit of every required item** (no extras, no omissions).  

#### Resolved Constraints
- **Excluded**: No evidence supports including `d`, `x`, or `e` when `gift_wrap: false` and `courier: false`.  
- **Untested**: Whether `a` or `b` are required for non-member, non-first-order customers.  

#### Uncertainty
- Cannot distinguish between required items and accidental inclusions in R04.  
- No data to confirm rules for `f`, `y`, or other attributes (`member`, `first_order`).  

*Cite*: R04 steps 1–6, outcome `task_success: false`.
