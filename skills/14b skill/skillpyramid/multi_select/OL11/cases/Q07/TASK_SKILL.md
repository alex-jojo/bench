# Onboarding Section Policy Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select onboarding sections based on five employee attributes (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote) using explicit policy rules, combining both abstract schema design and concrete implementation logic while preserving lower-level skill independence.

## Possible Strategies
Evaluate each catalog entry against explicit policy rules using employee facts, prioritizing cross_city_move and support_requested dependencies.

## Retrieved Lessons
- onboarding-section-policy-logic: Evaluates attributes against policy rules for section selection
- multi-select-ol11-r02: Handles cross_city_move and onboarding dependencies
- multi-select-ol11-r08: Manages relocation support and equipment handover logic

## Execution Checklist
1. Parse employee facts from work_order.flags
2. Check each catalog entry against policy rules:
   - "Relocation support" (e) is required when support_requested is true
   - "Appointment" (a) is always required (based on trajectory evidence)
   - Other sections are conditionally required based on their respective facts
3. Add required section IDs via add_section()
4. Submit final selection when complete

## Cautions
- Do not assume section requirements based on name similarity
- Verify policy rules explicitly for each catalog entry
- Handle cross_city_move and support_requested dependencies carefully
- Avoid adding sections not explicitly mandated by the facts

Current observations and environment feedback always override this skill.