---
name: multi-select-gb05-r05
description: |
  Gift Packing Skill for Profile-30 with Attribute-Driven Item Inclusion
---

# Gift Packing Skill for Profile-30 with Attribute-Driven Item Inclusion

## Applicability Rules
[reuse skill: attribute-to-item-mapping | when: `gift_wrap`, `first_order`, `birthday`, `member`, `courier` | provides: conditional item inclusion]

## Packing & Sealing Procedure
1. Execute the core conditional item inclusion logic from `attribute-to-item-mapping`.
2. Seal the box after confirming all required items are included and no extras are present.  

## Unresolved Uncertainty
- **c (Birthday card)**: The inclusion logic now follows the broader `birthday` attribute (per `attribute-to-item-mapping`), resolving ambiguity about `gift_wrap` dependency.
- **x/y**: No data exists to determine their inclusion conditions, as previously noted.
- **Task Success**: Final box sealing now strictly adheres to the shared conditional logic, aligning with verified constraints from `attribute-to-item-mapping`.
