# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the required section IDs for an onboarding work order based on employee attributes and company policy.

## Possible Strategies
1. Always include **Appointment (a)** as it is mandatory for all onboarding processes.
2. Include **Training schedule (c)** if the employee is attending cohort training (`cohort_training = true`).
3. Exclude **Relocation support (e)** when the employee is not moving cities (`cross_city_move = false`) and has not requested support (`support_requested = false`).
4. Avoid **Equipment handover (d)** when the company is not issuing equipment (`company_equipment = false`).
5. Do not include **Remote access (f)** if the employee does not usually work remotely (`normally_remote = false`).
6. Exclude **Referral award (x)** and **Anniversary benefit (y)** unless explicitly tied to the request or policy.

## Retrieved Lessons
- **Appointment (a)** is always required (confirmed by reward in step 1).
- **Training schedule (c)** is required when `cohort_training = true` (explicitly stated in the initial request).
- **Relocation support (e)** is excluded due to `cross_city_move = false` and `support_requested = false`.
- **Equipment handover (d)** is not required since `company_equipment = false`.
- **Remote access (f)** is not needed as `normally_remote = false`.
- **Referral award (x)** and **Anniversary benefit (y)** are excluded due to lack of explicit policy linkage.

## Execution Checklist
1. **Add section "a" (Appointment)** - Mandatory for all onboarding workflows.
2. **Add section "c" (Training schedule)** - Required when `cohort_training = true`.
3. **Verify no other sections are added** - Ensure no unneeded sections like "e", "d", "f", "x", or "y" are included.
4. **Submit** - Finalize the selection once all required sections are added.

## Cautions
- Do not assume section requirements based on names alone.
- Verify policy dependencies between facts.
- Avoid adding sections not explicitly required by the facts or policy.
- Prioritize sections tied directly to stated conditions (e.g., `cohort_training`, `support_requested`).

Current observations and environment feedback always override this skill.