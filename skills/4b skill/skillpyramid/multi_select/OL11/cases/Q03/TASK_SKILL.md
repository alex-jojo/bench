# Onboarding Sections Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct section IDs for the onboarding work order based on employee profile and company policy.

## Possible Strategies
1. Check each section's dependency on the provided facts.
2. Apply company policy rules for each section.
3. Ensure all required sections are included without duplicates.

## Retrieved Lessons
- Sections a (Appointment), b (Onboarding contact), and c (Training schedule) are required for onboarding.
- Section d (Equipment handover) is required when company_equipment is true.
- Section e (Relocation support) is not required if cross_city_move is false and support_requested is false.
- Section y (Anniversary benefit) is not required for standard onboarding.

## Execution Checklist
- [ ] Add section a (Appointment) - Required for onboarding contact.
- [ ] Add section b (Onboarding contact) - Required for new employee setup.
- [ ] Add section d (Equipment handover) - Required when company_equipment is true.
- [ ] Skip section e (Relocation support) - Not needed for non-cross-city moves.
- [ ] Skip section y (Anniversary benefit) - Not required for standard onboarding.

## Cautions
- Always verify section requirements against the company's fixed policy.
- Do not assume sections are required based on option names alone.
- Ensure no duplicates or missing sections in the final draft.