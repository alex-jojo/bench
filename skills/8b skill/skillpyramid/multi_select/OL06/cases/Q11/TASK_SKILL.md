# Onboarding Section Selection Based on Facts

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects required onboarding sections using fact-driven rules for new hires.

## Possible Strategies
1. Always include sections a (Appointment) and b (Onboarding contact) as mandatory components.
2. Add section d (Equipment handover) due to `company_equipment` being true.
3. Add section e (Relocation support) because `cross_city_move` is true, even though `support_requested` is false.
4. Add section f (Remote access) because `normally_remote` is true.
5. Always include section x (Referral award) as a default benefit.

## Retrieved Lessons
- **onboarding-section-selection-based-on-facts**: Use fact-based policy rules to determine required sections.
- **multi-select-ol06-r03**: Apply selection rules based on employee attributes, including cross-city moves triggering relocation support.
- **multi-select-ol06-r16**: Prioritize sections dependent on equipment and remote work status, even if some conditions are ambiguous.

## Execution Checklist
- **Add section a (Appointment)**: Always required for onboarding workflows.
- **Add section b (Onboarding contact)**: Mandatory to establish initial communication.
- **Add section d (Equipment handover)**: Company issues equipment (`company_equipment = true`).
- **Add section e (Relocation support)**: Employee is moving cross-city (`cross_city_move = true`), even without explicit support request.
- **Add section f (Remote access)**: Employee usually works remotely (`normally_remote = true`).
- **Add section x (Referral award)**: Always included as a default benefit.

## Cautions
- **Avoid adding section c (Training schedule)**: `cohort_training` is false, so it is not required.
- **Exclude section y (Anniversary benefit)**: No evidence of eligibility criteria in the facts.
- **Verify policy dependencies**: Ensure no duplicate sections are added and align with the specified conditions in the employee's attributes.

Current observations and environment feedback always override this skill.