# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the required onboarding sections based on employee attributes and company policy.

## Possible Strategies
1. Check each section's applicability based on the provided facts.
2. Use the company's fixed policy to determine which sections always apply, never apply, or depend on specific facts.
3. Consider the names of the sections and their relationship to the employee's attributes.

## Retrieved Lessons
- Section 'c' (Training schedule) is required when cohort_training is true.
- Section 'd' (Equipment handover) is required when company_equipment is true.
- Section 'e' (Relocation support) is required when cross_city_move is true, regardless of support_requested.
- Section 'f' (Remote access) is required when normally_remote is true.
- Section 'b' (Onboarding contact) is required as part of the onboarding process.

## Execution Checklist
- Check if cohort_training is true → add 'c' (Training schedule).
- Check if company_equipment is true → add 'd' (Equipment handover).
- Check if cross_city_move is true → add 'e' (Relocation support).
- Check if normally_remote is true → add 'f' (Remote access).
- Add 'b' (Onboarding contact) as part of the onboarding process.

## Cautions
- Do not assume that a section is required simply because its name matches an attribute of the request.
- The company's fixed policy may differ from everyday expectations.
- Always verify the applicability of each section based on the provided facts and policies.