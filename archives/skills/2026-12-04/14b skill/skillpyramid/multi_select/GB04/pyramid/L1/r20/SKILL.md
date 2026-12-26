---
name: multi-select-gb04-r20
description: |
  Provisional Skill for Gift Box Packing with Reused Birthday Card Logic
---

### Provisional Skill for Gift Box Packing

#### Applicability Rules (Based on R20, profile-25)
- **`c` (Birthday card)**: Delegated to [reuse skill: include-birthday-card-when-birthday-true | when: birthday is true | provides: inclusion of item c]
- **`f` (Extra cushioning pad)**: Included when **`courier` is true**.  
  - Observed in R20 where `courier: true` and `f` was packed.  
- **`a` (Tea)** and **`b` (Cookies)**: Possibly included when **`gift_wrap` is true**.  
  - Both were packed in R20 where `gift_wrap: true`, but no direct rule is confirmed due to limited data.  
- **Other items (`d`, `e`, `x`, `y`)**: Not included in this case, but no rule excludes them under these conditions.  

#### Packing Procedure
1. [reuse skill: include-birthday-card-when-birthday-true | when: birthday is true | provides: inclusion of item c]
2. Pack **`f`** if `courier: true`.  
3. Pack **`a`** and **`b`** if `gift_wrap: true` (tentative, requires further validation).  
4. Seal the box when all required items are added.  

#### Unresolved Uncertainty
- **`a` and `b`**: No evidence confirms they are required only when `gift_wrap: true`. Alternative explanations (e.g., standard items for all gift-wrapped orders) remain possible.  
- **Other items**: No data rules out their inclusion under these conditions.  

#### Notes
- R20 provides **no constraints** on `member`, `first_order`, or other attributes.  
- A single example cannot establish "always" or "never" rules. Further trajectories are needed to validate these provisional conditions.

## Constraints / Guardrails
- Relies on [reuse skill: include-birthday-card-when-birthday-true | when: birthday is true | provides: inclusion of item c] for birthday card inclusion logic
- Does not validate or modify the `birthday` attribute itself
- Maintains uncertainty around `a`, `b`, and other item inclusion rules due to limited data
