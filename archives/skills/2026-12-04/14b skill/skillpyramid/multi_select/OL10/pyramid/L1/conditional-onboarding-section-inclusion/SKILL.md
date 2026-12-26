---
name: conditional-onboarding-section-inclusion
description: |
  Determine which onboarding letter sections to include based on work order flags with mandatory, conditional, and exclusion rules
---

# Conditional Onboarding Section Inclusion Logic

## Purpose
Evaluate work order flags to determine which sections must be included in onboarding letters, which are conditionally required, and which must be excluded to avoid duplicates

## When to Use
When generating onboarding letters for new employees with varying work order attributes (cross_city_move, company_equipment, support_requested, cohort_training, normally_remote)

## Inputs / Expected Context
- Work order flags: cross_city_move, company_equipment, support_requested, cohort_training, normally_remote
- Reference data containing section fields (e.g., relocation_contact, training_session, access_slot)
- Policy constraints requiring no duplicate sections

## Workflow
1. Always include mandatory sections:
   - Section a (position/start date)
   - Section b (contact details)

2. Conditionally include sections based on flags:
   - Section c (equipment details) if company_equipment = true
   - Section d (handover method/date) if handover_method is specified
   - Section e (relocation details) if cross_city_move = true (may require support_requested = true in some cases)
   - Section f (training details) if cohort_training = true
   - Section g (access slot) if normally_remote = true

3. Exclude sections not triggered by any flag or reference data fields
4. Verify that each section is written exactly once (no duplicates)

## Verification
- Confirm mandatory sections a and b are always present
- Validate conditional sections match flag states
- Ensure no duplicate sections in the draft
- Check task success status confirms complete letter

## Constraints / Guardrails
- Strict exclusion of duplicate sections (even with correct fields)
- Sections may depend on up to two attributes (e.g., cross_city_move + support_requested)
- No section is required unless explicitly triggered by flag conditions or reference data
- Duplicates disqualify the letter regardless of field correctness

## Output
A complete onboarding letter draft containing:
- Mandatory sections a and b
- Conditionally included sections based on flag states
- No duplicate sections
- All required fields correctly mapped from work order reference data
