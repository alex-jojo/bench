# Onboarding Section Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required onboarding sections (a-y) by systematically evaluating five factual conditions about the employee.

## Possible Strategies
Evaluate each catalog entry against the five facts using the company's fixed policy, adding only sections that meet explicit criteria. Follow structured evaluation process from retrieved skills.

## Retrieved Lessons
- **onboarding-section-selection-policy**: Use structured evaluation process to check each catalog entry against the five facts.
- **multi-select-ol08-r15**: Training Schedule (c) is required if cohort_training is true. Appointment (a) is likely always required.
- **multi-select-ol08-r01**: Sections a and b are required for all new hires based on reward evidence, but policy warns against assuming requirements based on names.

## Execution Checklist
1. Check if cohort_training is true → add Training Schedule (c)
2. Check if company_equipment is true → add Equipment Handover (d) if applicable
3. Check if support_requested is true → add Relocation Support (e) if applicable
4. Check if normally_remote is true → add Remote Access (f) if applicable
5. Check if cross_city_move is true → add Relocation Support (e) if support_requested is true
6. Add Appointment (a) if explicitly required by policy or historical rewards
7. Exclude sections with no factual basis (e.g., x, y)

## Cautions
- Never assume section requirements based on section names alone
- Always verify against explicit policy rules for each section
- Exclude sections not directly tied to the five factual conditions
- Maintain strict separation between fact evaluation and section inclusion logic

Current observations and environment feedback always override this skill.