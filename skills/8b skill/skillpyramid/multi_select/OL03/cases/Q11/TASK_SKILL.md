# Onboarding Letter Generation (OL03)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generates an onboarding letter containing mandatory foundational sections and conditional sections based on employee attributes like cross-city moves, remote work status, and equipment needs.

## Possible Strategies
1. Use foundational sections for position/start date and contact info
2. Include conditional sections based on company_equipment, cross_city_move, and normally_remote attributes
3. Verify field values match work order reference data
4. Submit the completed draft with exactly one copy of each required section

## Retrieved Lessons
- Use mandatory sections A and B from position-start-date-contact-info skill
- Include Section D (Handover Details) when company_equipment is true
- Include Section F (Cross-City Move) when cross_city_move is true
- Include Section G (Remote Work) when normally_remote is true
- Ensure no duplicate sections and verify all fields match reference data

## Execution Checklist
1. Confirm company_equipment is true → write Section D with handover_method and handover_date
2. Confirm cross_city_move is true → write Section F with relocation_contact and relocation_deadline
3. Confirm normally_remote is true → write Section G with access_slot
4. Verify all sections A/B (position/start date/contact info) are included via reuse
5. Ensure no extra/duplicate sections are added
6. Call submit() when all required sections have correct field values

## Cautions
- Do not include sections when their conditions are not met
- Verify field values match work order reference data
- Reserve final submit call for completion verification
- Handle attribute interactions (e.g., cross_city_move + normally_remote)

Current observations and environment feedback always override this skill.