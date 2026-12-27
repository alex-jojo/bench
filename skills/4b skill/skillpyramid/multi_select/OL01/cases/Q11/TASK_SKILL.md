# Onboarding Sections Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the required onboarding sections based on employee facts and company policy.

## Possible Strategies
1. Check each catalog entry independently against the employee's facts
2. Apply company policy that sections may depend on one or two facts
3. Use the provided facts to determine which sections are required

## Retrieved Lessons
- Use the onboarding-requirements skill to determine sections based on employee facts
- Consider cross-city move as a factor that may require relocation support
- Normally remote employees may require remote access sections

## Execution Checklist
- Check company_equipment (true) → Equipment handover (d)
- Check cross_city_move (true) → Relocation support (e) is excluded because support_requested is false
- Check normally_remote (true) → Remote access (f)
- Verify that all selected sections are required based on policy and facts

## Cautions
- Do not assume that option names indicate requirements
- Verify that each section is required based on the company's fixed policy
- Ensure that all selected sections are exactly those required by the task
Current observations and environment feedback always override this skill.