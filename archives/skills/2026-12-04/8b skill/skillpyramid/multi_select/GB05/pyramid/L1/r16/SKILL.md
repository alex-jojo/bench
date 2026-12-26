---
name: multi-select-gb05-r16
description: |
  Gift Box Packing Rules for Profile-29 with Reused Attribute Mapping
---

### Skill: Gift Box Packing Rules for Profile-29

#### Applicability Rules
[reuse skill: attribute-to-item-mapping | when: gift_wrap, first_order, birthday | provides: conditional item inclusion]

#### Packing and Sealing Procedure
1. [reuse skill: attribute-to-item-mapping | when: gift_wrap, first_order, birthday | provides: conditional item inclusion]
2. Seal the box only after confirming all required items are included.  

#### Unresolved Uncertainty
- **Item `e` (Decorative ribbon):** While its absence in `R16` caused failure, no explicit rule confirms it is always required for `gift_wrap` = true.  
- **Item `f` (Extra cushioning pad):** Its inclusion in `R16` may be coincidental or part of a broader policy not fully captured in the data.  

#### Cited Evidence
- Trajectory `R16`: Missing `e` when `gift_wrap` = true led to task failure.  
- Trajectory `R16`: `c`, `f`, `a`, `b`, `d` were packed for `birthday` = true, `first_order` = true, and `gift_wrap` = true.
