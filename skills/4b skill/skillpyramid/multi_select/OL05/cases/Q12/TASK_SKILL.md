# Onboarding Sections for OL05 Work Order

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the required onboarding sections based on employee attributes and company policy.

## Possible Strategies
1. **Appointment (a)**: Always required for new hires.
2. **Training schedule (c)**: Required if cohort_training is true.
3. **Equipment handover (d)**: Required regardless of company_equipment status.
4. **Relocation support (e)**: Required if support_requested is true and cross_city_move is true.
5. **Remote access (f)**: Required if normally_remote is true.

## Retrieved Lessons
- **Appointment (a)**: Always required for new hires (confirmed by the employee starting on 2027-10-04).
- **Training schedule (c)**: Required for cohort_training = true.
- **Equipment handover (d)**: Required regardless of company_equipment status.
- **Relocation support (e)**: Required if support_requested = true and cross_city_move = true.
- **Remote access (f)**: Required if normally_remote = true.

## Execution Checklist
- **Add a (Appointment)**: Required for new hires.
- **Add c (Training schedule)**: Required for cohort_training = true.
- **Add d (Equipment handover)**: Required regardless of company_equipment status.
- **Add e (Relocation support)**: Required if support_requested = true and cross_city_move = true.
- **Add f (Remote access)**: Required if normally_remote = true.

## Cautions
- **Referral award (x)**: Not required as no fact supports it.
- **Anniversary benefit (y)**: Not required as no anniversary event is mentioned.
- Always verify each section's applicability independently based on the policy, not intuitive assumptions.