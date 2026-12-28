# Onboarding Sections Selection for OL05

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the required onboarding sections based on employee attributes and company policy.

## Possible Strategies
Evaluate each section's dependency on the provided facts and apply according to company policy. Use the five facts and policy guidelines to determine which sections are required.

## Retrieved Lessons
- **multi-select-ol05-r19**: Use facts to determine section applicability.
- **multi-select-ol05-r02**: Identify required sections based on context.

## Execution Checklist
1. **Appointment (a)**: Required for new hires (confirmed by the employee starting on 2027-10-04 and the initial request to prepare the welcome letter).
2. **Equipment handover (d)**: Required because the company is issuing equipment (`company_equipment` is true).
3. **Relocation support (e)**: Not required because `support_requested` is false.
4. **Remote access (f)**: Not required because `normally_remote` is false.
5. **Referral award (x)**: Not required as there is no evidence linking it to the employee’s conditions.
6. **Anniversary benefit (y)**: Not required as there is no evidence of an anniversary.

## Cautions
- Do not assume section requirements based on names alone; follow policy guidelines strictly.
- Check each section independently based on the provided facts and company policy.
- The policy may differ from everyday expectations, so rely solely on the given facts and reference material.