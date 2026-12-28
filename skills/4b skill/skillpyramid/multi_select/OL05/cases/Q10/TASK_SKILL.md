# Onboarding Sections Based on Employee Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the required onboarding sections based on employee attributes such as cohort training, cross-city moves, and relocation support requests.

## Possible Strategies
1. Check each section's applicability against the five facts.
2. Use the company's fixed policy to determine which sections apply.
3. Avoid adding sections based on names alone; rely on explicit policy and facts.

## Retrieved Lessons
- **`a` (Appointment):** Required for new hires (confirmed by the employee starting on 2027-10-04 and the initial request to "prepare the welcome letter").
- **`c` (Training schedule):** Required for employees attending cohort training (fact: `cohort_training` is true).
- **`d` (Equipment handover):** Required for employees moving between cities (`cross_city_move` is true), despite `company_equipment` being false. Policy allows this section regardless of equipment issuance.
- **`e` (Relocation support):** Required because `support_requested` is true, and the employee is moving (though `cross_city_move` is true, the policy does not mandate relocation support unless explicitly requested).

## Execution Checklist
- **`a` (Appointment):** Add if the employee is new and needs a welcome letter.
- **`c` (Training schedule):** Add if `cohort_training` is true.
- **`d` (Equipment handover):** Add if `cross_city_move` is true, regardless of `company_equipment`.
- **`e` (Relocation support):** Add if `support_requested` is true.

## Cautions
- Do not assume sections are required based on names alone; rely on explicit policy and facts.
- `f` (Remote access) is not required if `normally_remote` is false.
- `x` (Referral award) and `y` (Anniversary benefit) are not required unless explicitly supported by facts.