# Onboarding Section Selection with Support Request

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select onboarding sections based on employee attributes and policy rules when relocation support is requested

## Possible Strategies
1. Check support_requested flag status
2. Verify cross_city_move and company_equipment flags
3. Apply policy rules for section dependencies
4. Add required sections using add_section tool

## Retrieved Lessons
- When support_requested is true, relocation support section 'e' is required regardless of cross_city_move status
- Appointment section 'a' may be required if policy mandates it for support requests
- Avoid adding sections based on flag names alone; follow policy dependencies

## Execution Checklist
- Check draft state before adding sections
- Add 'e' for relocation support when support_requested is true
- Verify no duplicate sections
- Submit when all required sections are added

## Cautions
- Do not assume sections are required based on flag names
- Follow policy overrides for cross-city moves and equipment issuance
- Ensure no duplicate section additions

Current observations and environment feedback always override this skill.