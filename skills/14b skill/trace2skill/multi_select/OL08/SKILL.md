# Complete skill directory

## File SKILL.md

---
name: ol08-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

Evaluate each catalog section against these conditions:
- **Section a**: Always required (fields: position, start_date)
- **Section b**: Required if company_equipment is true (fields: equipment_type, pickup_date)
- **Section c**: Required if cross_city_move is true (fields: relocation_contact, relocation_deadline, benefit_name)
- **Section d**: Required if normally_remote is false OR handover_method is provided (fields: handover_method, handover_date, access_slot, referral_code)
- **Section e**: Required if support_requested is true (fields: support_details)
- **Section f**: Always required (fields: access_slot, referrer_name)
- Exclude equipment-related sections when company_equipment is explicitly false
- Verify all flags and reference data fields explicitly before omitting sections


## New Section

## Validation Checkpoints
- [ ] Confirm field values match reference data exactly
- [ ] Verify section order follows onboarding workflow stages
- [ ] Ensure no duplicate sections in draft before submission
## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Check flags in the work order
2. For each true flag, append the corresponding required section with its fields
3. Use `write_section()` for each required section, copying fields directly from the work order's reference data
4. Validate draft: Check for duplicates and ensure all required sections are included based on attribute conditions
5. Final validation: Ensure all required sections are present with correct fields before submission
6. See [applicability checklist](references/applicability-checklist.md) for detailed section-to-attribute mappings


## File references/applicability-checklist.md

---
name: applicability-checklist
description: Section inclusion rules based on work order attributes
---
# Applicability Checklist

## Section Requirements by Attribute

| Section ID | Required When | Fields to Include |
|----------|----------------|-------------------|
| a | Always | position, start_date |
| b | company_equipment: true | equipment_type, pickup_date |
| c | cross_city_move: true | relocation_contact, relocation_deadline, benefit_name |
| d | normally_remote: false OR handover_method: provided | handover_method, handover_date, access_slot, referral_code |
| e | support_requested: true | support_details |
| f | Always | access_slot, referrer_name |

