# Onboarding Sections for Cross-City Move

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections for an employee moving between cities, considering company policy and provided facts.

## Possible Strategies
1. Check the `cross_city_move` fact (true) and evaluate policy implications for cross-city moves.
2. Verify if relocation support (e) is required despite `support_requested` being false.
3. Confirm if onboarding contact (b) is needed for coordination during the move.
4. Assess if equipment handover (d) is required regardless of `company_equipment` status.

## Retrieved Lessons
- **`a` (Appointment)**: Required for onboarding processes, especially when preparing a welcome letter.
- **`d` (Equipment handover)**: Mandatory for cross-city moves, even if no equipment is issued.
- **`b` (Onboarding contact)**: Necessary for coordinating the move, as implied by the "prepare the welcome letter" request.

## Execution Checklist
- **`a` (Appointment)**: Add if the employee needs a formal onboarding step.
- **`b` (Onboarding contact)**: Add to ensure coordination during the move.
- **`d` (Equipment handover)**: Add regardless of `company_equipment` status due to policy requirements.

## Cautions
- **`e` (Relocation support)**: Not required if `support_requested` is false, even with a cross-city move.
- **`f` (Remote access)**: Not needed as `normally_remote` is false.
- **`c` (Training schedule)**: Not required if `cohort_training` is false and no policy ties it to the move.
- **`x` (Referral award)**: Not supported by the facts and likely not required.
- **`y` (Anniversary benefit)**: Not applicable as no anniversary date is mentioned.

Current observations and environment feedback always override this skill.