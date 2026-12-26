# Onboarding Section Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the required onboarding sections (a-f,x,y) for new employees based on five factual attributes and company policy rules.

## Possible Strategies
Evaluate each catalog entry against employee facts using policy rules that may differ from intuitive expectations. Always verify against policy rules rather than assuming requirements based on section names.

## Retrieved Lessons
- **onboarding-section-selection-policy**: Provides framework for evaluating sections against policy rules. Always include section a (Appointment) for all new hires. Include section c (Training schedule) if cohort_training is true. Include section e (Relocation support) if both support_requested and cross_city_move are true.
- **multi-select-ol01-r01**: Confirms that section f (Remote access) is included when normally_remote is true. Section a is always required for new hires.
- **multi-select-ol01-r15**: Indicates that cross_city_move = true correlates with inclusion of x (Referral award) and y (Anniversary benefit), but these are policy-driven inclusions not directly tied to specific attributes.
- **multi-select-ol01-r20**: Emphasizes checking sections against onboarding facts. Sections x and y may be part of a fixed policy requiring them regardless of specific conditions.

## Execution Checklist
1. **Always include** section a (Appointment) for all new hires.
2. **Include** section c (Training schedule) if cohort_training is true.
3. **Include** section e (Relocation support) if both support_requested and cross_city_move are true.
4. **Exclude** sections d (Equipment handover) and f (Remote access) since company_equipment and normally_remote are false.
5. **Exclude** sections x (Referral award) and y (Anniversary benefit) unless explicitly required by company-wide policy (not directly tied to specific attributes in this case).

## Cautions
- Do not assume section requirements based on name matches; always verify against policy rules.
- Some sections may depend on combinations of facts (e.g., e requires both support_requested and cross_city_move).
- Ensure no duplicates in draft. Submit only when all required sections are selected exactly once.

Current observations and environment feedback always override this skill.