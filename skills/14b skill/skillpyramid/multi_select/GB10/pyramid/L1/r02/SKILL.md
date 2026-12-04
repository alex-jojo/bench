---
name: multi-select-gb10-r02
description: |
  Provisional Skill for Gift Box Packing (Instance R02) with atomic reuse
---

### Provisional Skill for Gift Box Packing (Instance R02)

#### Item Inclusion Conditions (Based on Single Trajectory)
- **a (Tea)**: Packed in this case, but no clear attribute correlation. May be a default item or require further evidence.  
- **b (Cookies)**: Packed here; potential association with non-birthday orders (birthday: false), but unconfirmed.  
- **c (Birthday card)**: [reuse skill: pack-birthday-card-and-cushioning | when: birthday: true | provides: item c inclusion]
- **d (Tasting sample)**: Packed here; possible inclusion for non-gift-wrapped orders (gift_wrap: false), but untested.  
- **e (Decorative ribbon)**: Not packed (gift_wrap: false). May be excluded when gift_wrap is false.  
- **f (Extra cushioning pad)**: [reuse skill: pack-birthday-card-and-cushioning | when: courier: true | provides: item f inclusion]
- **x (Brand sticker)**: Not packed; no evidence for member-specific inclusion (member: true).  
- **y (Coaster)**: Packed here; potential association with store membership (member: true), but unconfirmed.  

#### Packing and Sealing Procedure
1. Use [reuse skill: pack-birthday-card-and-cushioning] to handle conditional packing of `c` and `f` based on `birthday` and `courier` attributes.
2. Pack remaining items (a, b, d, y) according to observed trajectory, ensuring exactly one unit of each required item.  
3. Seal the box only when all required items are included and no extraneous items are present.  

#### Unresolved Uncertainties
- **Single-trajectory limitations**: No comparison to other orders with same attributes (e.g., member: true, gift_wrap: false).  
- **Ambiguous inclusions**: Items like `a`, `b`, and `d` may be required by default or under unstated conditions.  
- **Missing exclusions**: No evidence confirms whether `x` or `f` are ever required.  

#### Cited Observations
- Trajectory **R02** shows packing of `a`, `y`, `b`, `d` under conditions (member: true, birthday: false, gift_wrap: false). Task failed, suggesting discrepancies in required items or overpacking.  

> Note: This skill reflects provisional rules derived from one episode. Further data is needed to distinguish tested conditions from untested possibilities.
