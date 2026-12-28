# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the required section IDs for an onboarding work order based on employee flags and company policy.

## Possible Strategies
1. Evaluate each section's dependency on employee flags.
2. Apply company policy to determine required sections.
3. Ensure no duplicates or missing sections.

## Retrieved Lessons
- **Onboarding contact (b)** is implied by the need to coordinate a welcome letter, though the policy does not explicitly tie this to the facts.
- **Equipment handover (d)** is required when company_equipment is true, but in this case, it is false.
- **Relocation support (e)** is required when support_requested is true, but in this case, it is false.
- **Appointment (a)** is not strictly dictated by policy but may be required for scheduling.

## Execution Checklist
- **Check flags**: All flags are false (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote).
- **Evaluate sections**:
  - **b (Onboarding contact)**: Implied by the need for a welcome letter.
  - **a (Appointment)**: May be required for scheduling, though not explicitly dictated by policy.
  - **Other sections**: Not required based on the flags.

## Cautions
- Policy may override flag-based requirements; always verify against catalog definitions.
- The initial request to prepare an onboarding letter may necessitate sections like "Onboarding contact" (b) even if not explicitly required by the facts.