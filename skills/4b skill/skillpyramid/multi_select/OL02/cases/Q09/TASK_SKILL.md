# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the required onboarding sections based on employee profile attributes and company policy.

## Possible Strategies
Evaluate each section's applicability using the provided facts and policy, ensuring compliance with the company's fixed rules.

## Retrieved Lessons
- Use fact-based evaluation instead of name-based assumptions.
- Prioritize sections directly tied to the given facts (cross_city_move, support_requested).

## Execution Checklist
- **cross_city_move**: True → Relocation support (e) is required if support_requested is true.
- **support_requested**: True → Relocation support (e) is required.
- **normally_remote**: False → Remote access (f) is not required.
- **company_equipment**: False → Equipment handover (d) is not required.
- **cohort_training**: False → Training schedule (c) is not required.
- **onboarding contact (b)**: Required for new hires.
- **appointment (a)**: Required for onboarding processes.

## Cautions
Avoid assuming section requirements based on names; strictly follow the policy and facts.