# Complete skill directory

## File SKILL.md

---
name: ol05-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

Evaluate work order flags against these conditions:
- **Universal sections**: Always include a (Position/Start Date), b (Contact Info), and f (Access Slots) as they contain foundational onboarding data.
- **Conditional sections**: Include based on flag combinations:
  - Relocation Support (c): cross_city_move=true AND support_requested=true
  - Equipment Issuance (e): company_equipment=true
  - Remote Work Setup (d): normally_remote=true
  - Training Program (f): cohort_training=true
- See [references/applicability-evidence.md](references/applicability-evidence.md) for detailed flag combinations, required fields, and validation notes.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

### Validation Steps
1. Verify section requirements using flags (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote) and reference data.
2. For conditional sections (e.g., c, d, e, f), confirm flag combinations are met (e.g., cross_city_move AND support_requested for section c).
3. Use `write_section()` only with field values directly copied from the work order reference data (e.g., `relocation_deadline` must match exact YYYY-MM-DD format).
4. Check the draft array to ensure sections are not duplicated.
5. Submit immediately after appending all required sections with correct fields, avoiding extraneous content.


## File references/applicability-evidence.md

---
name: applicability-evidence
description: Flag-to-section mappings, required fields, and validation rules for onboarding letters
---
# Section Inclusion Policy

## Universal Sections (Always Included)
- **a (Position/Start Date)**: Required in all cases
- **b (Contact Info)**: Required in all cases
- **f (Access Slots)**: Required in all cases

## Conditional Sections
| Section ID | Section Name          | Required Flags                          | Required Fields                                                                 |
|------------|-----------------------|-----------------------------------------|---------------------------------------------------------------------------------|
| c          | Relocation Support    | cross_city_move=true AND support_requested=true | relocation_contact, relocation_deadline (YYYY-MM-DD), access_slot               |
| d          | Remote Work Setup     | normally_remote=true                    | handover_method (must be 'courier delivery'), pickup_location                  |
| e          | Equipment Issuance    | company_equipment=true                  | benefit_name (must include 'book voucher'), issuance_date                      |
| f          | Training Program      | cohort_training=true                    | training_start_date, virtual_access_link                                      |

## Field Validation Rules
- `handover_method` must exactly match 'courier delivery'
- `benefit_name` must include 'book voucher'
- `relocation_deadline` must be in YYYY-MM-DD format
- `relocation_contact` must include name and phone number from reference data

