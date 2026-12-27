# Onboarding Sections Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the required onboarding sections based on employee profile facts including cohort training, company equipment, cross city move, support requested, and normally remote.

## Possible Strategies
1. Check each section's policy requirements
2. Map employee facts to applicable sections
3. Add sections one at a time using add_section()
4. Submit when all required sections are added

## Retrieved Lessons
- Use onboarding-requirements for fact-driven decisions
- Delegates to onboarding-requirements for validation
- Follows multi-select-ol01-r03's fact-based selection pattern
- Incorporates multi-select-ol01-r05's delegation approach

## Execution Checklist
1. Check if cohort_training is true → add "c" (Training schedule)
2. Check if company_equipment is true → add "d" (Equipment handover)
3. Check if cross_city_move is true → add "e" (Relocation support) [per policy, but excluded in this case]
4. Check if support_requested is true → add "e" (Relocation support) [excluded due to policy]
5. Check if normally_remote is true → add "f" (Remote access)
6. Add "b" (Onboarding contact) as standard requirement
7. Submit when all required sections are added

## Cautions
- Only add sections that match the company's fixed policy
- Verify section requirements with the catalog
- Avoid duplicates and ensure all required sections are included
- Current observations and environment feedback always override this skill