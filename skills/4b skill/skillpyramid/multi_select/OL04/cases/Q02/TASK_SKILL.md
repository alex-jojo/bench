# Onboarding Letter Sections

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identify required section IDs for an onboarding letter based on employee profile attributes and company policy.

## Possible Strategies
1. Check each catalog entry against the provided facts and policy rules.
2. Use retrieved skills to determine which sections are required based on the employee's profile.
3. Ensure each selected section aligns with the company's fixed policy.

## Retrieved Lessons
- When cohort_training is true, sections a (Appointment), c (Training schedule), and x (Referral award) are required.
- When company_equipment is false, section d (Equipment handover) is not required.
- When support_requested is false, section e (Relocation support) is not required.
- When normally_remote is false, section f (Remote access) is not required.

## Execution Checklist
- Check if cohort_training is true (it is) → add a (Appointment) and c (Training schedule).
- Check if company_equipment is false (it is) → do not add d (Equipment handover).
- Check if support_requested is false (it is) → do not add e (Relocation support).
- Check if normally_remote is false (it is) → do not add f (Remote access).
- Check if referral award is required (it is) → add x (Referral award).

## Cautions
- Do not assume section requirements based on option names alone.
- Always verify against the company's fixed policy.
- Ensure no duplicate or missing sections are added.