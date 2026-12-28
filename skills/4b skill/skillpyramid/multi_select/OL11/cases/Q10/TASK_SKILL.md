# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the required onboarding sections based on employee profile and company policy.

## Possible Strategies
- Check each section's policy requirements
- Match sections to employee profile facts
- Follow company policy guidelines

## Retrieved Lessons
- Sections a (Appointment), b (Onboarding contact), and c (Training schedule) are required for cross-city moves and new employee status.
- Relocation support (e) may be required if support is requested, but policy requires verification.
- Equipment handover (d) and remote access (f) are not required based on current facts.

## Execution Checklist
- Check if cross_city_move is true → Add section a (Appointment) and b (Onboarding contact)
- Check if cohort_training is true → Add section c (Training schedule)
- Check if support_requested is true → Add section e (Relocation support)
- Check if company_equipment is false → Do not add section d (Equipment handover)
- Check if normally_remote is false → Do not add section f (Remote access)

## Cautions
- Verify section requirements with company policy
- Do not assume section requirements based on section names
- Only add sections that match the employee profile and policy guidelines