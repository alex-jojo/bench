# Onboarding Letter Generation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate an onboarding letter with required sections based on employee attributes, ensuring correct field values from work_order.reference and proper section inclusion according to policy.

## Possible Strategies
1. Always include sections A (Position & Start Date) and B (Contact Information)
2. Determine additional sections based on attribute combinations (max 2 attributes per section)
3. Write sections with exact field values from work_order.reference
4. Submit the letter after all required sections are correctly implemented

## Retrieved Lessons
- Sections A and B are always required (mandatory for all work orders)
- Cross-city moves require relocation section (cross_city_move: true)
- Normally remote status requires remote work section (normally_remote: true)
- Company equipment provision requires equipment section (company_equipment: true)
- Training details are included when cohort_training is true (cohort_training: false in this case)

## Execution Checklist
1. Write Section A with position and start_date from reference data
2. Write Section B with contact_name and contact_email from reference data
3. Write Relocation Section with relocation_contact, relocation_deadline, handover_method, and handover_date (cross_city_move: true)
4. Write Equipment Section with company_equipment status and benefit_name (company_equipment: true)
5. Write Remote Work Section with normally_remote status, access_slot, and referral_code (normally_remote: true)
6. Submit the letter after all sections are written

## Cautions
- Ensure no duplicate sections are written
- Verify all fields match work_order.reference values exactly
- Respect the maximum of two attributes per section requirement
- Reserve one call for submit() after all sections are written
- Do not include sections outside defined policy conditions

Current observations and environment feedback always override this skill.