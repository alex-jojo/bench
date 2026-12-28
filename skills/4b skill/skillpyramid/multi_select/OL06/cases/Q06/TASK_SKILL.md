# Onboarding Section Selection for Normally Remote Employee

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the required onboarding sections for an employee who is normally remote, based on the provided facts and policy.

## Possible Strategies
1. Evaluate the "normally_remote" fact to determine required sections.
2. Check other facts (cohort_training, company_equipment, cross_city_move, support_requested) to identify applicable sections.
3. Apply the policy to map facts to sections, considering that section names do not necessarily indicate requirements.

## Retrieved Lessons
- **Appointment (a):** Required for scheduling the welcome letter, as the employee’s start date is specified.
- **Onboarding contact (b):** Required for new hires (evident from the request for a welcome letter).
- **Equipment handover (d):** Included despite company_equipment being false, possibly due to a policy requiring equipment-related steps regardless of issuance.
- **Relocation support (e):** Added because cross_city_move is true, even though support_requested is false, indicating the policy mandates support for movers.

## Execution Checklist
- **Check "normally_remote":** True, so consider sections related to remote access or appointments.
- **Check "cohort_training":** False, so training schedule (c) may not be required.
- **Check "company_equipment":** False, so equipment handover (d) may not be required.
- **Check "cross_city_move":** False, so relocation support (e) may not be required.
- **Check "support_requested":** False, so relocation support (e) is not required.
- **Check "normally_remote":** True, so remote access (f) may be required.

## Cautions
- Policy may vary; avoid assuming section requirements from names alone.
- The inclusion of sections like d or e may depend on unresolved policy nuances.
- Always verify against the provided facts and policy, not just the section names.