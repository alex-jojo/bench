---
name: multi-select-gb06-r07
description: |
  Provisional Skill for Gift Box Packing with Conditional Logic
---

### Provisional Skill for Gift Box Packing with Conditional Logic

#### Applicability Rules (Based on R07)
- **c (Birthday card)**: Required when `birthday: true`.  
  *Evidence*: Present in R07 where `birthday: true`. No conflicting data.  
- **e (Decorative ribbon)**: Required when `gift_wrap: true`.  
  *Evidence*: Present in R07 where `gift_wrap: true`.  
- **a (Tea) and b (Cookies)**: Included if `first_order: true` (per conditional-item-inclusion).  
- **f (Extra cushioning pad)**: Required when `courier: true`.  
  *Evidence*: Present in R07 where `courier: true`.  
- **d (Tasting sample), x (Brand sticker), y (Coaster)**: Not included in R07. No evidence for inclusion under any condition.  

#### Procedure
[reuse skill: conditional-item-inclusion | when: evaluating item inclusion based on order attributes | provides: list of item IDs to pack]
1. Use the `conditional-item-inclusion` skill to determine required items based on current order attributes.
2. Pack all items returned by the `conditional-item-inclusion` skill.
3. Seal the box only when all required items are included.  

#### Unresolved Uncertainties
- **e (Decorative ribbon)**: Could be optional if `gift_wrap: true` but not required.  
- **d (Tasting sample)**: Tentatively included if `courier: true` (requires further validation).  
- **x (Brand sticker) and y (Coaster)**: No clear rule for inclusion; excluded unless additional conditions are validated.  

#### Notes
- This skill is provisional; more data is needed to confirm rules for `d`, `x`, `y`, and conditional exclusions.  
- R07 is the only trajectory available; no comparisons to failed attempts or alternate profiles.
