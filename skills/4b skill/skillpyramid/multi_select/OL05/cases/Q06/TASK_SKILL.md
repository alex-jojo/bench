# Onboarding Sections for Normally Remote Employees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the required onboarding sections for an employee who usually works remotely, based on the provided facts and company policy.

## Possible Strategies
1. **Evaluate the "normally_remote" fact**: Since it is true, sections related to remote access (f) are likely required.
2. **Check for other dependencies**: Sections like "Appointment" (a) may be required for scheduling onboarding steps.
3. **Avoid sections not supported by facts**: Exclude sections like equipment handover (d) if company_equipment is false, and relocation support (e) if support_requested is false.

## Retrieved Lessons
- **Section a (Appointment)**: Required for new hires and scheduling onboarding steps.
- **Section f (Remote access)**: Required for employees who usually work remotely.
- **Section d (Equipment handover)**: Excluded because company_equipment is false.
- **Section e (Relocation support)**: Excluded because support_requested is false.

## Execution Checklist
- **Add "a" (Appointment)**: Required for scheduling the welcome letter.
- **Add "f" (Remote access)**: Required for normally remote employees.
- **Do not add "d", "e", "x", or "y"**: These are not supported by the facts.

## Cautions
- Do not assume sections are required based on their names; strictly follow the policy and facts.
- Ensure each section is added exactly once and only when supported by the facts.
- Submit only when all required sections are added without duplicates or missing sections.