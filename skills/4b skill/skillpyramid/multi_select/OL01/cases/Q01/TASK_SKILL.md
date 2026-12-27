# Onboarding Section Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections based on employee facts and company policy.

## Possible Strategies
Evaluate each section's dependency on the five employee facts. Select sections that apply when facts are true, or are universally required.

## Retrieved Lessons
- onboarding-requirements: Sections are added based on explicit facts and policy.
- multi-select-ol01-r05: Sections are added only when facts are true.
- multi-select-ol01-r08: Sections are added based on specific facts and policy.

## Execution Checklist
- Check each section's dependency on cohort_training, company_equipment, cross_city_move, support_requested, and normally_remote.
- Add sections only when their corresponding facts are true.
- Ensure no untested sections are included.
- Verify that sections match the employee's facts and policy.

## Cautions
- Do not assume section requirements match option names.
- Verify each section's dependency explicitly.
- If no facts are true, no sections are required.
- The final draft must contain exactly the required sections.