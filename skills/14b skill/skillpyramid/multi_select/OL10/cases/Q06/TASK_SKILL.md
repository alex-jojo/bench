# Onboarding Section Remote Access Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections for employees who usually work remotely based on company policy and employee attributes

## Possible Strategies
Use policy-based conditional checks against employee attributes to determine required sections, prioritizing remote-work-related sections when normally_remote is true

## Retrieved Lessons
- onboarding-section-selection-logic: Provides pattern for conditional selection based on employee attributes
- onboarding-section-selection-policy: Establishes framework for policy-based section selection
- multi-select-ol10-r04: Confirms Remote Access (f) is required when normally_remote is true
- multi-select-ol10-r11: Highlights need to explicitly verify sections against policy rules rather than assumptions

## Execution Checklist
1. Evaluate employee attributes: normally_remote is true
2. Check policy rules for sections related to remote work
3. Add "Remote access" (f) to draft as it is explicitly required when normally_remote is true
4. Verify no other sections are required based on current facts (cohort_training=false, company_equipment=false, cross_city_move=false, support_requested=false)
5. Submit draft containing only "f"

## Cautions
Do not assume section requirements based solely on name matches; always verify against policy rules and employee attributes. Avoid adding sections like "Appointment" (a) without explicit policy justification. Ensure no sections are added without clear fact-based policy support.

Current observations and environment feedback always override this skill.