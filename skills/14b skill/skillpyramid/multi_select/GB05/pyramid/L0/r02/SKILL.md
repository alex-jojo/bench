---
name: multi-select-gb05-r02
description: |
  Provisional Skill for Gift Box Packing
---

### Provisional Skill for Gift Box Packing

#### Item Inclusion Rules (Based on R02)
- **c (Birthday card)**: Always required when `birthday` is **true**.  
  *Evidence*: Packed in R02 where `birthday: true`. No conflicting examples provided.

- **e (Decorative ribbon), b (Cookies), d (Tasting sample), a (Tea)**:  
  *Unresolved*. Observed in R02 but no explicit attribute correlation is confirmed. Could be tied to `first_order: true` or other factors, but insufficient data to rule out alternative explanations (e.g., default items for all orders).

- **Other items (x, y, f)**: Not mentioned in R02. No evidence for inclusion or exclusion.

#### Packing Procedure
1. Pack **c (Birthday card)** if `birthday: true`.  
2. Pack **e, b, d, a** if `first_order: true` (tentative; requires validation).  
3. Seal the box only when all required items are included and no extraneous items are present.

#### Uncertainties
- **R02** does not confirm whether items **e, b, d, a** are required by `first_order: true` or if they are standard defaults.  
- No evidence exists to determine rules for **x (Brand sticker)**, **y (Coaster)**, or **f (Extra cushioning pad)**.  
- **gift_wrap: false** in R02, but no indication of how this affects item selection (e.g., absence of wrapping materials).  

#### Constraints from R02
- A successful box included **e, c, b, d, a** under conditions: `birthday: true`, `first_order: true`, `gift_wrap: false`.  
- No failed attempts in R02 to compare against.  

> Note: This skill is provisional. Additional trajectories are needed to validate or refute the tentative rules for items **e, b, d, a** and to define inclusion conditions for **x, y, f**.
