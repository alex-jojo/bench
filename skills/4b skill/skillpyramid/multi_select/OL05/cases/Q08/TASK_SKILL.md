# Onboarding Sections Based on Support

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select onboarding sections based on employee attributes, particularly when support is requested.

## Possible Strategies
1. Check the `support_requested` fact. If true, include `e` (Relocation support).
2. Verify other sections based on fact dependencies, such as `cohort_training`, `company_equipment`, `cross_city_move`, and `normally_remote`.

## Retrieved Lessons
- **`e` (Relocation support)** is required when `support_requested` is true, as per the policy.
- **`a` (Appointment)** is included for new hires, as implied by the "prepare the welcome letter" request.
- **`d` (Equipment handover)** is included even if `company_equipment` is false, as the policy may require it regardless of issuance.
- **`f` (Remote access)** is untested and not required if `normally_remote` is false.

## Execution Checklist
- **`e` (Relocation support)**: Required because `support_requested` is true.
- **`a` (Appointment)**: Required for new hires and the welcome letter process.
- **`d` (Equipment handover)**: Included despite `company_equipment` being false, as the policy may require it regardless.
- **`f` (Remote access)**: Not required because `normally_remote` is false.

## Cautions
- Do not assume other sections are required unless explicitly tied to facts.
- Verify each section's policy independently, as the policy may differ from expectations.
- The inclusion of `d` depends on the company's fixed policy, which may vary.