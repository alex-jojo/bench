# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections based on employee profile facts and policy rules.

## Possible Strategies
Evaluate each section's policy requirements against the employee's profile facts (support_requested, cross_city_move, etc.).

## Retrieved Lessons
- **Section a (Appointment)** is required for onboarding, as the employee needs a welcome letter.
- **Section b (Onboarding contact)** is directly tied to onboarding processes for a new hire.
- **Section e (Relocation support)** is included despite the employee not requesting support (support_requested = false), but this may depend on untested policy assumptions.
- **Section f (Remote access)** is required if the employee usually works remotely (normally_remote = true), but in this case, it is false.

## Execution Checklist
- **Check support_requested**: True, but cross_city_move is false, so relocation support (e) may not be required.
- **Check normally_remote**: False, so remote access (f) is not required.
- **Check company_equipment**: False, so equipment handover (d) is not required.
- **Check cohort_training**: False, so training schedule (c) is not required.
- **Check cross_city_move**: False, so relocation support (e) is not required.

## Cautions
- Policy may differ from literal name interpretations; always verify against explicit facts.
- Untested possibilities (e.g., referral award x or anniversary benefit y) should be excluded unless explicitly supported.
- The final draft must include each required section exactly once, in any order.