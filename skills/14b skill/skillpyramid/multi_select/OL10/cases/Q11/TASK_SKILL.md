# Onboarding Section Selection Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional selection of onboarding sections (a-y) based on employee attributes and policy rules, ensuring compliance with company-defined conditions.

## Possible Strategies
1. Parse employee attributes from work_order.flags
2. Evaluate each catalog section against policy conditions
3. Add matching section IDs to draft using add_section
4. Submit when all required sections are selected

## Retrieved Lessons
- **onboarding-section-selection-logic**: Provides abstract pattern for conditional section selection
- **onboarding-section-selection-policy**: Defines core logic for attribute-based section selection
- **multi-select-ol10-r10**: Equipment handover (d) is required when company_equipment is true. Relocation support (e) requires both cross_city_move and support_requested to be true.
- **multi-select-ol10-r19**: Appointment (a) and Onboarding contact (b) are standard sections required for all onboarding workflows. Equipment handover (d) is required when company_equipment is true. Training schedule (c) is excluded when cohort_training is false. Remote access (f) is excluded when normally_remote is true.

## Execution Checklist
1. **Check company_equipment**: If true, add section `d` (Equipment handover)
2. **Check cross_city_move and support_requested**: If both true, add section `e` (Relocation support)
3. **Check cohort_training**: If false, exclude section `c` (Training schedule)
4. **Check normally_remote**: If true, do not assume section `f` (Remote access) is required
5. **Standard sections**: Include `a` (Appointment) and `b` (Onboarding contact) as they are standard for all onboarding workflows
6. **Exclude unrelated sections**: Do not add `x` (Referral award) or `y` (Anniversary benefit) unless explicitly required by policy

## Cautions
- Do not assume section requirements based solely on name matches (e.g., "Remote access" does not automatically imply `normally_remote` is relevant)
- Must strictly follow policy rules even if they contradict intuitive expectations
- Must verify each section independently against the five defined facts
- Avoid adding sections like `x` or `y` unless explicitly tied to referral or anniversary policies

Current observations and environment feedback always override this skill.