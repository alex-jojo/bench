---
name: multi-select-gb03-r12
description: |
  Skill: Gift Box Packing Policy for Profile-14 with conditional item inclusion
---

### Skill: Gift Box Packing Policy for Profile-14

#### Applicability Rules
- **a (Tea)**: Required when `gift_wrap` is true.
- **b (Cookies)**: Required when `gift_wrap` is true.
- **c (Birthday card)**: Required when `birthday` is true.
- **d (Tasting sample)**: Required when `first_order` is true.
- **e (Decorative ribbon)**: [reuse skill: conditional-include-e-f | when: gift_wrap is true | provides: e inclusion]
- **f (Extra cushioning pad)**: [reuse skill: conditional-include-e-f | when: courier is true | provides: f inclusion]
- **x (Brand sticker)**: Unresolved (no evidence in provided records).
- **y (Coaster)**: Unresolved (no evidence in provided records).

#### Packing and Sealing Procedure
1. **Pack** items `a`, `b`, `d`, and invoke [reuse skill: conditional-include-e-f | when: gift_wrap is true | provides: e inclusion] for `e` and [reuse skill: conditional-include-e-f | when: courier is true | provides: f inclusion] for `f` based on their respective conditions (`gift_wrap`, `courier`, etc.).
2. **Seal** the box only after confirming the box contains exactly one unit of each required item and no others.

#### Unresolved Uncertainty
- **x, y**: No evidence in the provided records confirms or rules out their inclusion conditions. Further testing is required to determine their applicability. 

#### Evidence Summary
- **R12** (successful): Items `a`, `b`, `d`, and `e` were included in the sealed box when `gift_wrap` (true), `first_order` (true), and `birthday` (false). This aligns with the rules for `a`, `b`, `d`, and the conditional inclusion of `e`. 
- **Excluded items**: `c` (birthday card) was not included, consistent with `birthday` being false. `f`, `x`, and `y` were not included, but their conditions remain untested.
