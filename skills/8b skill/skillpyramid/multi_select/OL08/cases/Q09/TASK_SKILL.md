# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections based on employee attributes and relocation status using policy-based rules.

## Possible Strategies
1. Check if `support_requested` is true to require section 'e' (Relocation support)
2. Verify if `company_equipment` is true for section 'd' (Equipment handover)
3. Confirm if `normally_remote` is true for section 'f' (Remote access)
4. Validate if `cross_city_move` requires additional sections

## Retrieved Lessons
- Section 'e' (Relocation support) is required when `support_requested` is true
- Section 'd' (Equipment handover) is required when `company_equipment` is true
- Section 'a' (Appointment) may be required by default but lacks explicit policy linkage
- Sections 'x' and 'y' lack direct policy justification for this scenario

## Execution Checklist
1. Add section 'e' (Relocation support) - Required when support_requested is true
2. Verify if other sections apply based on current facts
3. Submit when all required sections are added

## Cautions
- Do not assume section requirements based on names alone
- Verify each catalog entry independently against policy
- Cross-city move and support request are critical factors
- The policy may require additional sections not explicitly mentioned

Current observations and environment feedback always override this skill.