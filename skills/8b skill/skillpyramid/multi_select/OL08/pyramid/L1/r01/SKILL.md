---
name: multi-select-ol08-r01
description: |
  Provisional Skill: Onboarding Letter Section Inclusion Rules with Shared Components
---

# Provisional Skill: Onboarding Letter Section Inclusion Rules

## Purpose
Determines which sections to include in onboarding letters by reusing foundational sections and applying attribute-based rules for additional content.

## When to Use
When generating onboarding letters for employees with varying attributes. Reuses mandatory sections for all employees and adds conditional sections based on specific criteria.

## Inputs / Expected Context
- employee's position
- start date
- contact name
- email address
- attribute values (cross_city_move, support_requested, company_equipment, normally_remote)

## Workflow
[reuse skill: always-required-sections | when: letter foundation needed | provides: mandatory sections a and b]
1. If `cross_city_move` is true, include Section E (Relocation Info) with fields: relocation_status, support_details
2. If `support_requested` is true, add additional support fields to Section E
3. If `company_equipment` is true, include Section C (Equipment Details) with fields: equipment_list, distribution_date
4. If `normally_remote` is true, include Section D (Remote Setup) with fields: remote_tools, setup_guidance

## Verification
Confirm:
- Sections a and b are present with correct fields from always-required-sections
- Section E appears when `cross_city_move` is true
- Additional fields in Section E match `support_requested` status
- Sections C and D appear based on their respective attribute values

## Constraints / Guardrails
- Sections must be included exactly once per condition
- Field values must match reference data
- No overlapping sections allowed
- Conditional sections only appear when their attribute triggers are met

## Output
Onboarding letter with mandatory sections a and b, plus conditional sections E, C, or D based on employee attributes
