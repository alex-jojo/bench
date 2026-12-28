# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the required section IDs for an onboarding work order based on employee attributes and company policy.

## Possible Strategies
1. **Check cohort_training status**: If true, include "Training schedule" (c).
2. **Assess normally_remote status**: If true, include "Remote access" (f).
3. **Verify onboarding requirements**: Include "Appointment" (a) and "Onboarding contact" (b) for new hires.
4. **Evaluate relocation support**: Exclude "Relocation support" (e) if cross_city_move is false and support_requested is false.
5. **Check equipment handover**: Exclude "Equipment handover" (d) if company_equipment is false.

## Retrieved Lessons
- **Training schedule (c)** is required when cohort_training is true.
- **Remote access (f)** is required when normally_remote is true.
- **Appointment (a)** and **Onboarding contact (b)** are necessary for new hires regardless of remote status.
- **Relocation support (e)** is only required if cross_city_move is true and support_requested is true.
- **Equipment handover (d)** is only required if company_equipment is true.

## Execution Checklist
- **cohort_training**: true → add "c (Training schedule)".
- **normally_remote**: true → add "f (Remote access)".
- **cross_city_move**: false → exclude "e (Relocation support)".
- **company_equipment**: false → exclude "d (Equipment handover)".
- **support_requested**: false → exclude "e (Relocation support)".

## Cautions
- Policy may override attribute-based assumptions; verify section applicability against fixed rules.
- "Onboarding contact" (b) and "Appointment" (a) are required for new hires regardless of remote status.
- "Remote access" (f) is required for normally remote employees, even if not explicitly stated in the policy.
- "Training schedule" (c) is required for cohort training, even if not explicitly stated in the policy.