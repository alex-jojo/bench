# Onboarding Letter Generator Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate onboarding letters with conditional section inclusion based on employee attributes while ensuring correct field values from reference data.

## Possible Strategies
1. Always include sections A (Position/Start Date) and B (Contact Information)
2. Evaluate attributes to determine conditional sections (C: Training, D: Relocation, E: Equipment, F: Benefits)
3. Write sections with exact field values from reference data
4. Submit when all required sections are properly included

## Retrieved Lessons
- Sections A and B are always required (observed in all successful attempts)
- Cohort training triggers Section C with training details
- Benefits section (F) is included when benefit_name is present
- Relocation sections (D) depend on cross_city_move/support_requested
- Equipment section (E) depends on company_equipment flag

## Execution Checklist
1. Verify mandatory sections A and B are included
   - Section A: position, start_date
   - Section B: contact_name, contact_email
2. Check attributes for conditional sections:
   - If cohort_training is true → include Section C with training_session and training_date
   - If benefit_name is present → include Section F with benefit_name
   - If cross_city_move or support_requested is true → include Section D with relocation_contact and relocation_deadline
   - If company_equipment is true → include Section E with access_slot
3. Ensure no duplicate sections are written
4. Validate all fields match reference data exactly
5. Submit when all required sections are properly included

## Cautions
- Incorrect section inclusion or field values will cause failure
- Attribute combinations may trigger unexpected section requirements
- Always verify fields match reference data exactly
- Reserve one call for submission

Current observations and environment feedback always override this skill.