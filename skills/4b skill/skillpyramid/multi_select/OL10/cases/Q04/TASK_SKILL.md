# Onboarding Sections Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct section IDs for an onboarding work order based on employee attributes and company policy.

## Possible Strategies
1. Check each catalog entry against the provided facts
2. Apply company policy rules for each section
3. Ensure sections are required based on the given attributes

## Retrieved Lessons
- Sections depend on specific employee attributes (cohort_training, company_equipment, etc.)
- Policy may differ from literal interpretations of section names
- Use the provided facts to determine section applicability

## Execution Checklist
- [ ] Check if cohort_training is true → require Training schedule (c)
- [ ] Check if company_equipment is true → require Equipment handover (d)
- [ ] Check if onboarding is required → require Onboarding contact (b)
- [ ] Verify no other sections are required based on policy
- [ ] Add selected sections one at a time
- [ ] Submit when all required sections are added

## Cautions
- Do not assume sections are required based on literal names
- Verify each section's applicability independently
- Ensure no duplicate or missing sections
- Follow the 12-call limit and submission rules
Current observations and environment feedback always override this skill.