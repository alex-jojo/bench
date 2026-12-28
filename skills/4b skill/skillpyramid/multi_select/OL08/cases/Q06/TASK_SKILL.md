# Onboarding Sections for Remote Employees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the required onboarding sections based on the employee's profile, particularly their remote status and other factual conditions.

## Possible Strategies
1. **Check employee attributes** against the catalog to determine which sections are required.
2. **Prioritize remote-related sections** when applicable, as per the employee's normally_remote status.
3. **Avoid assumptions** based solely on section names; strictly follow policy and factual dependencies.

## Retrieved Lessons
- **Remote access (f)** is required when the employee usually works remotely (`normally_remote = true`).
- **Relocation support (e)** is only required if the employee requested it (`support_requested = true`), which is not the case here.
- **Equipment handover (d)** is only required if the company issues equipment (`company_equipment = true`), which is not the case here.
- **Training schedule (c)** is only required if the employee attends cohort training (`cohort_training = true`), which is not the case here.
- **Onboarding contact (b)** and **Appointment (a)** are not explicitly required by the facts, despite their relevance to onboarding processes.

## Execution Checklist
- **Check** if `normally_remote` is true. If yes, add section `f` (Remote access).
- **Check** if `support_requested` is true. If yes, add section `e` (Relocation support). Otherwise, exclude it.
- **Check** if `company_equipment` is true. If yes, add section `d` (Equipment handover). Otherwise, exclude it.
- **Check** if `cohort_training` is true. If yes, add section `c` (Training schedule). Otherwise, exclude it.
- **Check** if `cross_city_move` is true. If yes, add section `e` (Relocation support). Otherwise, exclude it.
- **Check** if `normally_remote` is false. If yes, exclude section `f` (Remote access).

## Cautions
- Do not assume sections are required based solely on their names. Follow the policy and factual dependencies strictly.
- Ensure no duplicates or missing sections are added. Submit only when all required sections are included exactly once.
- The policy may allow flexibility, but evidence-based inclusion is critical.