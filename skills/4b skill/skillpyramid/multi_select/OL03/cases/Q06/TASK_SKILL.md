# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections based on employee profile facts and company policy.

## Possible Strategies
1. Check each section's dependency on profile facts.
2. Apply policy rules to determine applicability.
3. Select sections that match the employee's profile and company policy.

## Retrieved Lessons
- **a (Appointment)** is required for scheduling the welcome letter, as the employee is new and needs onboarding.
- **b (Onboarding contact)** is necessary for coordinating the welcome process.
- **f (Remote access)** is implied by `normally_remote: true`, though it was not added in the trajectory.
- **e (Relocation support)** is untested: while `cross_city_move` is false, `support_requested` is false, and the policy does not explicitly require relocation support in this case.

## Execution Checklist
- **a**: Required for onboarding contact.
- **b**: Required for coordinating onboarding.
- **f**: Considered for remote access, but policy may not require it.
- **e**: Not required due to `cross_city_move` and `support_requested` being false.

## Cautions
- Policy overrides section names; verify facts before applying.
- Untested possibilities (e.g., relocation support) must be excluded if not directly tied to the facts.
- Strict alignment with the facts is required to avoid failed submissions.