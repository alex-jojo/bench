---
name: multi-select-gb04-r14
description: |
  Provisional Skill for Gift Box Packing
---

### Provisional Skill for Gift Box Packing

#### Inclusion Conditions (Based on R14, task_id: profile-13)
- **c (Birthday card)**: [reuse skill: include-birthday-card-when-birthday-true | when: birthday is true | provides: inclusion of item c]
- **e (Decorative ribbon)**: Required when `gift_wrap` is **true** (observed in R14, step 3).  
- **a (Tea)** and **b (Cookies)**: Included in this profile, but no attribute-specific rule is confirmed (only observed in this case; could be baseline items or tied to untested combinations like `first_order` or `member`).  
- **d (Tasting sample)**, **f (Extra cushioning pad)**, **x (Brand sticker)**, **y (Coaster)**: Not included in this profile; no evidence of inclusion under these attributes.  

#### Packing Procedure
1. [reuse skill: include-birthday-card-when-birthday-true | when: birthday is true | provides: inclusion of item c]
2. Pack **b (Cookies)**, **a (Tea)**, and **e (Decorative ribbon)** when `gift_wrap` is true.  
3. Seal the box after all required items are added (no extra copies).  

#### Unresolved Uncertainty
- **a (Tea)** and **b (Cookies)**: Their inclusion may depend on untested attributes (e.g., `first_order` or `member` status). This example alone cannot confirm if they are always required or tied to other conditions.  
- **d (Tasting sample)** and **f (Extra cushioning pad)**: Could be excluded due to `courier` being false, but this is speculative.  

#### Evidence
- R14 successfully sealed a box containing `["b", "a", "e", "c"]` under `birthday: true`, `gift_wrap: true`, and `first_order: true`.  
- No other trajectories are available to confirm or refute alternative rules.  

> Note: This skill is provisional. Additional data is needed to distinguish between baseline inclusions and attribute-dependent rules.
