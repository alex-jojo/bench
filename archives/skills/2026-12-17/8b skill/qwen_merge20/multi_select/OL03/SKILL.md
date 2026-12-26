

```markdown
# Onboarding Section Selection Skill

## Application Procedure
1. Begin with an empty draft.
2. Add sections one at a time based on the following rules.
3. Submit only when all required sections are added exactly once.

## Conditional Rules
- **Add 'a' (Appointment)** always. This is a mandatory onboarding step.
- **Add 'e' (Relocation support)** if `cross_city_move = true` (employee is moving from another city), regardless of `support_requested` status. This is explicitly required for cross-city moves.
- **Add 'f' (Remote access)** if `normally_remote = true` (employee usually works remotely).
- **Add 'd' (Equipment handover)** if `company_equipment = true` (company will issue equipment).
- **Add 'c' (Training schedule)** if `cohort_training = true` (employee will attend cohort training).
- **Exclude 'x' (Referral award)** and **'y' (Anniversary benefit)** unless explicitly tied to policy conditions (no direct linkage in provided evidence).

## Unresolved Cases
- **Section 'e' (Relocation support)**: Added in cases where `support_requested = false` but `cross_city_move = true`, suggesting a policy prioritizing cross-city moves over relocation requests. However, this remains untested in other scenarios.
- **Section 'y' (Anniversary benefit)**: Included in some trajectories when `normally_remote = true`, but this lacks explicit policy justification. Its inclusion depends on untested rules.
- **Section 'd' (Equipment handover)**: Omitted in some cases despite `company_equipment = true`, indicating potential dependencies (e.g., remote work status) or policy gaps.

## Exceptions and Precedence
- If `cross_city_move = true`, **'e' (Relocation support)** takes precedence over `support_requested` status.
- **'a' (Appointment)** is always required, even if other sections are omitted.
- **'c' (Training schedule)** is required only if `cohort_training = true`, not for all training types.

## Output Requirements
- Submit only when the draft contains exactly the required sections (no extras, duplicates, or omissions).
- Failed submissions do not invalidate previously rewarded steps.
```