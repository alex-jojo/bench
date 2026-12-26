# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the required onboarding sections (a-f,x,y) for new employees based on five factual attributes and company policy rules.

## Possible Strategies
Evaluate each catalog entry against the five facts using the company's fixed policy rules. Add sections only when explicitly required by the facts.

## Retrieved Lessons
- **onboarding-section-selection-policy**: Always include section a (Appointment) for all new hires. Include section f (Remote access) when normally_remote is true.
- **multi-select-ol01-r18**: Confirm that sections d, e, and f are conditionally required based on company_equipment, support_requested, and normally_remote flags respectively.
- **multi-select-ol01-r20**: Verify that sections x and y are policy-driven inclusions, not tied to specific attributes in this case.

## Execution Checklist
1. **Always include** section a (Appointment) for all new hires
2. **Include** section f (Remote access) if normally_remote is true
3. **Exclude** sections c (Training schedule), d (Equipment handover), and e (Relocation support) as their conditions (cohort_training, company_equipment, support_requested/cross_city_move) are false
4. **Exclude** sections x (Referral award) and y (Anniversary benefit) as no facts justify their inclusion
5. Submit when draft contains exactly the required IDs

## Cautions
- Do not assume sections are required based solely on name matching
- Follow policy rules strictly even if they contradict intuitive expectations
- Treat x and y as policy-driven inclusions only when explicitly justified by other facts

Current observations and environment feedback always override this skill.