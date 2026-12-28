# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the required onboarding sections based on employee profile facts and company policy.

## Possible Strategies
- Check each section's applicability based on the five facts and the catalog.
- Use the policy to determine if a section is required, even if its name doesn't directly match a fact.
- Prioritize sections that are explicitly required by the facts and policy.

## Retrieved Lessons
- **"Appointment" (a)** is required for onboarding processes, as the employee is new and needs a welcome letter.
- **"Onboarding contact" (b)** is required for coordinating the onboarding workflow.
- **"Relocation support" (e)** is not required if the employee did not request it (support_requested = false), even if they are moving (cross_city_move = true).
- **"Training schedule" (c)** is not required if the employee is not attending cohort training (cohort_training = false).
- **"Equipment handover" (d)** is not required if company_equipment = false.
- **"Remote access" (f)** and **"Referral award" (x)**/**"Anniversary benefit" (y)** are not required based on the provided facts.

## Execution Checklist
- Check if **cross_city_move** is true and **support_requested** is false. If so, **Relocation support (e)** is not required.
- Check if **cohort_training** is false. If so, **Training schedule (c)** is not required.
- Check if **company_equipment** is false. If so, **Equipment handover (d)** is not required.
- Check if **normally_remote** is false. If so, **Remote access (f)** is not required.
- Check if **support_requested** is false. If so, **Referral award (x)** and **Anniversary benefit (y)** are not required.

## Cautions
- Do not assume sections are required based solely on their names. Always check the policy and facts.
- If the policy is ambiguous, prioritize sections that are explicitly required by the facts.
- The final selection must include each required section exactly once, in any order.