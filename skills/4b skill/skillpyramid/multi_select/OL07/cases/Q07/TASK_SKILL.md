# Onboarding Sections for Cross-City Move

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the required onboarding sections for an employee moving between cities, based on the provided facts and policy guidelines.

## Possible Strategies
1. **Check cross-city move status**: If true, evaluate other facts to determine required sections.
2. **Evaluate other facts**: Use cohort_training, company_equipment, support_requested, and normally_remote to determine section applicability.
3. **Apply catalog section dependencies**: Check each section's policy requirements independently.

## Retrieved Lessons
- **Section a (Appointment)** is required for onboarding, as the employee is new and needs a welcome letter.
- **Section b (Onboarding contact)** is required for coordination with the new hire.
- **Section c (Training schedule)** is not required if cohort_training is false.
- **Section d (Equipment handover)** is not required if company_equipment is false.
- **Section e (Relocation support)** is not required if support_requested is false.
- **Section f (Remote access)** is not required if normally_remote is false.
- **Sections x and y** are not required as there is no evidence linking them to the facts.

## Execution Checklist
- **Add section a (Appointment)**: Required for preparing the welcome letter.
- **Add section b (Onboarding contact)**: Required for coordination with the new employee.
- **Do not add section c (Training schedule)**: cohort_training is false.
- **Do not add section d (Equipment handover)**: company_equipment is false.
- **Do not add section e (Relocation support)**: support_requested is false.
- **Do not add section f (Remote access)**: normally_remote is false.
- **Do not add sections x and y**: No evidence links them to the facts.

## Cautions
- Policy states option names do not guarantee requirements; verify against facts and catalog entries.
- Cross-city move does not automatically require relocation support or equipment handover.
- Always check the current facts before adding any section.