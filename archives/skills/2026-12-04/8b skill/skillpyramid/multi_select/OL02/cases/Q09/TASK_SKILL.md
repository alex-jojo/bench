# Onboarding Letter Generation Skill (OL02)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate onboarding letters by applying attribute-based section inclusion rules, writing required sections with reference data fields, and submitting the completed draft.

## Possible Strategies
1. Always include sections a (Position/Start Date) and b (Contact Information)
2. Add relocation support section (c) when cross_city_move and support_requested are true
3. Include handover details (d) when cross_city_move is true
4. Add benefit section (f) when benefit_name is provided
5. Validate all sections before submission

## Retrieved Lessons
- Delegates section inclusion logic to shared rules while maintaining task-specific workflow
- Ensures mandatory sections a and b are always included
- Validates field values match reference data when sections are included
- Prevents duplicate sections through policy-based inclusion checks

## Execution Checklist
1. Write section a with position and start date from reference data
2. Write section b with contact information from reference data
3. Check cross_city_move and support_requested flags
4. If both are true, write section c with relocation support details
5. If cross_city_move is true, write section d with handover method and date
6. If benefit_name is provided, write section f with benefit details
7. Validate all sections have correct field values from reference data
8. Submit the completed draft when all required sections are included

## Cautions
- Assumes correct interpretation of policy conditions
- Requires exact field-value matches from reference data
- Limited to 12 tool calls including submission
- Prevents duplicate sections through policy-based inclusion checks
- Must follow exact section field requirements from the catalog

Current observations and environment feedback always override this skill.