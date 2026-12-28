# Onboarding Letter Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the required section IDs for an onboarding letter based on employee profile attributes, including cross-city move and relocation support requests.

## Possible Strategies
1. Check for cross-city move and relocation support request facts.
2. Apply sections based on explicit policy rules and fact dependencies.
3. Avoid assumptions about section requirements based on option names.

## Retrieved Lessons
- **multi-select-ol10-r17**: Relocation support (e) is excluded if support_requested is false, but included if true.
- **multi-select-ol10-r16**: Appointment (a) and onboarding contact (b) are required for new hires.

## Execution Checklist
- **Appointment (a)**: Required for new hires needing onboarding coordination.
- **Relocation support (e)**: Required if support_requested is true and cross_city_move is true.
- **Onboarding contact (b)**: Required for new hires needing contact coordination.
- **Training schedule (c)**: Not required if cohort_training is false.
- **Equipment handover (d)**: Not required if company_equipment is false.
- **Remote access (f)**: Not required if normally_remote is false.
- **Referral award (x)** and **Anniversary benefit (y)**: Not required based on provided facts.

## Cautions
- Do not assume section requirements based on option names; rely on explicit profile attributes.
- Cross-city move and support_requested facts are critical for determining e and a.
- Policy flexibility allows optional sections not explicitly tied to facts.