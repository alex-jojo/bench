# Onboarding Remote Sections

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select catalog sections for an onboarding work order when the employee is normally remote, based on provided facts and policy.

## Possible Strategies
1. Check the "normally_remote" fact to determine if remote access (f) is required.
2. Include "Appointment" (a) if scheduling is implied by the onboarding process.
3. Include "Onboarding contact" (b) for coordination with the new employee.
4. Avoid including sections like "Relocation support" (e) or "Referral award" (x) unless explicitly stated in facts.

## Retrieved Lessons
- **a (Appointment)** is required for preparing a welcome letter, even if not explicitly stated in policy.
- **f (Remote access)** is required when "normally_remote" is true.
- **e (Relocation support)** and **x (Referral award)** are untested possibilities and should be excluded unless explicitly supported by facts.

## Execution Checklist
- **Check "normally_remote"**: If true, add **f (Remote access)**.
- **Check "cohort_training"**: If false, exclude **c (Training schedule)**.
- **Check "company_equipment"**: If false, exclude **d (Equipment handover)**.
- **Check "support_requested" and "cross_city_move"**: If both false, exclude **e (Relocation support)**.
- **Check "normally_remote" and other flags**: If all other flags are false, add **a (Appointment)** and **b (Onboarding contact)**.

## Cautions
- Do not assume "Relocation support" (e) or "Referral award" (x) are required unless explicitly stated in facts.
- Policy may allow untested possibilities, but they should be excluded unless directly supported by the employee's profile.
- Always verify that sections align with the employee's current status and company policy.