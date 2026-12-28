# Onboarding Sections Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the required onboarding sections based on employee attributes such as cohort training, company equipment, and relocation status.

## Possible Strategies
1. Check each section's policy requirements and fact dependencies.
2. Apply sections where facts explicitly match policy criteria.
3. Avoid adding sections without direct fact support.

## Retrieved Lessons
- **`a` (Appointment)**: Required for new hires (confirmed by the employee starting on 2027-10-04 and the initial request to "prepare the welcome letter").
- **`c` (Training schedule)**: Required for employees attending cohort training (`cohort_training = true`).
- **`d` (Equipment handover)**: Required for employees receiving company equipment (`company_equipment = true`).

## Execution Checklist
- **`a`**: Add if the employee is new and a welcome letter is required.
- **`c`**: Add if `cohort_training` is true.
- **`d`**: Add if `company_equipment` is true.
- **`e`**: Only add if `support_requested` is true (not applicable here).
- **`f`**: Only add if `normally_remote` is true (not applicable here).
- **`x` and `y`**: Only add if explicitly supported by facts (not applicable here).

## Cautions
- Do not assume sections are required based on names alone.
- Verify each section's applicability against the policy and facts.
- Avoid adding sections without direct fact support.
- The policy may allow sections under broader conditions not specified in the current facts.