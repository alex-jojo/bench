---
name: onboarding-letter-section-logic
description: |
  Determine conditional section inclusion and field accuracy for onboarding letters based on work order attributes
---

# Onboarding Letter Section Logic

## Purpose
Determine which sections to include in onboarding letters based on work order attributes (normally_remote, cross_city_move, support_requested, company_equipment, cohort_training) and ensure exact field value matching from reference data.

## When to Use
When preparing onboarding letters for new employees, to ensure all required sections are included based on work order flags and that field values match reference data exactly.

## Inputs / Expected Context
- Work order attributes: normally_remote, cross_city_move, support_requested, company_equipment, cohort_training
- Reference data containing exact field values for all potential sections
- Catalog of available sections with their required fields

## Workflow
1. Always include mandatory sections (position/start date, contact info)
2. Evaluate work order attributes to determine conditional sections:
   - Include training details if cohort_training is true
   - Include relocation info if cross_city_move and support_requested are true
   - Include access slot if normally_remote is true or cohort_training is true
   - Include equipment handover if company_equipment is true
3. Copy field values verbatim from reference data for all included sections
4. Ensure each required section is included exactly once with correct fields
5. Verify no duplicate sections are added

## Verification
- Confirm all required sections are included based on attribute evaluations
- Validate all field values match reference data exactly
- Ensure no duplicate sections are present in the draft

## Constraints / Guardrails
- Duplicate sections are strictly prohibited
- Field values must match reference data exactly (even if section is correctly included)
- Section inclusion depends on up to two attributes per section
- Always include mandatory sections regardless of attribute values

## Output
A complete onboarding letter draft containing exactly one copy of every required section with all fields correctly populated from reference data, and no extraneous or duplicate sections.
