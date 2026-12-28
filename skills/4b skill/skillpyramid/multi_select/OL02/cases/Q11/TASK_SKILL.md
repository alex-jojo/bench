# Onboarding Sections Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the required section IDs for an onboarding work order based on employee profile facts and company policy.

## Possible Strategies
1. Evaluate each section's applicability based on the provided facts.
2. Use the catalog of sections and their descriptions to determine which sections are required.
3. Ensure that each selected section aligns with the company's fixed policy.

## Retrieved Lessons
- Sections a (Appointment), b (Onboarding contact), d (Equipment handover), and f (Remote access) are required based on the employee's profile.
- Section e (Relocation support) is not required despite the cross-city move, as support was not requested.
- Sections x (Referral award) and y (Anniversary benefit) are not required as they are not mentioned in the facts.

## Execution Checklist
- Check if company_equipment is true (d is required).
- Check if cross_city_move is true but support_requested is false (e is not required).
- Check if normally_remote is true (f is required).
- Include a (Appointment) and b (Onboarding contact) as standard onboarding steps.
- Exclude x (Referral award) and y (Anniversary benefit) as they are not mentioned in the facts.

## Cautions
- Do not assume that an option is required simply because its name matches an attribute of the request.
- Always base decisions on the provided facts and company policy.
- Ensure that each section is added exactly once and in the correct order.