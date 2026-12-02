---
name: gift-box-packing-conditional
description: |
  Packs gift box items based on gift_wrap and birthday attributes using shared mapping logic
---

### Skill: Gift Box Packing Based on Gift Wrap and Birthday

#### Applicability Rules
- **Reuses** attribute-to-item-mapping when `gift_wrap` and `birthday` are true
- **Packs** items returned by the mapping logic for these conditions
- **Excludes** all other items not specified in the mapping output

#### Packing & Sealing Procedure
1. [reuse skill: attribute-to-item-mapping | when: gift_wrap and birthday are true | provides: required items]
2. **Pack** all items from the mapping output
3. **Avoid** packing any items not explicitly returned by the mapping logic
4. **Seal** only when the box contains **exactly** the items from the mapping output (no extras, no omissions)

#### Verification
- Confirm items are packed exactly when `gift_wrap` and `birthday` are true
- Ensure no unneeded items are included
- Validate that item `d` is included when `first_order` is true (per mapping constraints)
- Confirm item `y` remains excluded under these conditions (per R19 evidence)

#### Constraints / Guardrails
- Only applicable when `gift_wrap` and `birthday` are both true
- Items are required based on at most two attributes
- `y` is never required for `gift_wrap` = false (confirmed in R01)
- `f` is always required for `courier` = true (confirmed in R03)
- No additional items may be packed beyond mapping output
