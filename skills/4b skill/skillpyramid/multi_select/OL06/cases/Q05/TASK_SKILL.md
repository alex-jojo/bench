# Onboarding Section Selection Based on Employee Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the required onboarding sections based on employee attributes such as cohort training, remote work status, and equipment issuance.

## Possible Strategies
1. **Check each section's applicability** using the five facts (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote).
2. **Verify requirements** against the policy, which may require sections based on movement status, training, or remote work.
3. **Avoid assumptions** about section requirements based on names alone.

## Retrieved Lessons
- **Appointment (a)**: Required for new hires (evident from the need for onboarding coordination).
- **Onboarding contact (b)**: Required for new hires (evident from the need for contact coordination).
- **Training schedule (c)**: Required due to cohort training (cohort_training: true).
- **Equipment handover (d)**: Not required when company_equipment is false (company_equipment: false).
- **Relocation support (e)**: Not required as cross_city_move is false and support_requested is false.
- **Remote access (f)**: Not required as normally_remote is true (employee works remotely).
- **Referral award (x)**: Unrelated to onboarding for a new hire.
- **Anniversary benefit (y)**: Irrelevant to onboarding for a new hire.

## Execution Checklist
- **Check cohort_training**: If true, add "Training schedule (c)".
- **Check normally_remote**: If true, avoid "Remote access (f)".
- **Check company_equipment**: If false, avoid "Equipment handover (d)".
- **Check cross_city_move and support_requested**: If false, avoid "Relocation support (e)".
- **Confirm "Appointment (a)" and "Onboarding contact (b)"** as required for new hires.

## Cautions
- Do not assume sections are required based on names alone. Verify applicability using the facts and policy.
- The policy may require sections based on factors beyond the five defined facts (e.g., referral programs or anniversary benefits for new hires).
- Always ensure each required section is added exactly once, with no duplicates or missing sections.