# Onboarding Letter Section Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate onboarding letters by evaluating catalog sections against flag-driven inclusion rules and populating fields from reference data.

## Possible Strategies
1. Always include sections a (Position/Start Date) and b (Contact Info)
2. Conditionally include sections based on flag values:
   - Section d (Equipment Issuance) if `company_equipment` is true
3. Copy fields directly from reference data for included sections
4. Avoid duplicate sections and ensure all required sections are included exactly once

## Retrieved Lessons
- Universal rule for section inclusion requires checking flag conditions and reference data fields
- Sections a and b are unconditional requirements
- Section d is triggered by `company_equipment: true` flag
- Field values must exactly match reference data (e.g., `handover_method` and `handover_date`)

## Execution Checklist
1. Verify work_order flags: `company_equipment` is true
2. Write section a with fields from reference: position and start_date
3. Write section b with contact_name and contact_email
4. Write section d with handover_method and handover_date from reference
5. Confirm no other flags (cohort_training, support_requested, etc.) require additional sections
6. Ensure no duplicate sections are added
7. Submit when all required sections are correctly included

## Cautions
- Strictly follow policy conditions for section inclusion
- Ensure field values are copied directly from work_order reference data
- Avoid duplicate sections which invalidate the letter
- Verify all required sections are included before submission
- Task failure occurs if any required section is missing or contains incorrect fields

Current observations and environment feedback always override this skill.