# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the required section IDs for an onboarding work order based on employee profile facts and catalog policies.

## Possible Strategies
Evaluate each catalog entry against the five facts to determine applicability. Prioritize sections related to cross-city move and onboarding processes.

## Retrieved Lessons
- **multi-select-ol10-r17**: Cross-city move relevance and exclusion of relocation support when support is not requested.
- **multi-select-ol10-r12**: Onboarding process linkage and untested possibilities for referral award and anniversary benefit.

## Execution Checklist
- **Check cross_city_move (true)**: Requires onboarding coordination (Appointment a).
- **Check support_requested (false)**: Excludes relocation support (e).
- **Check cohort_training (false)**: Excludes training schedule (c).
- **Check company_equipment (false)**: Excludes equipment handover (d).
- **Check normally_remote (false)**: Excludes remote access (f).
- **Check untested sections (x, y)**: No policy links to facts, so exclude.

## Cautions
- Do not assume section requirements based on option names. Always verify against the five facts and catalog policies.
- Cross-city move does not automatically require relocation support if support is not requested.
- Untested sections (x, y) should be excluded unless explicitly required by policy.