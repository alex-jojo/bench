

```markdown
# Onboarding Section Selection Skill

## Application Procedure
1. Begin with an empty draft.
2. Add sections one at a time, using the conditional rules below.
3. Submit when all required sections are added exactly once.

## Conditional Rules
- **Always Required**:
  - `a` (Appointment): Always required. Add first.

- **Conditional Requirements**:
  - `b` (Onboarding contact): Add if `support_requested = true`.
  - `c` (Training schedule): Add if `cohort_training = true`.
  - `d` (Equipment handover): Add if `company_equipment = true`.
  - `e` (Relocation support): Add if `support_requested = true` **or** `cross_city_move = true` (conflict resolved by precedence: `support_requested` takes priority).
  - `f` (Remote access): Add if `normally_remote = true`.

## Unresolved Cases
1. **Section `e` (Relocation support)**:
   - If both `support_requested = true` and `cross_city_move = true`, the policy may prioritize `support_requested` as the trigger. However, this conflict remains unresolved in the reference material.

2. **Section `y` (Anniversary benefit)**:
   - No explicit policy condition links it to the facts. Its inclusion is untested and may depend on unobserved rules (e.g., automatic for new hires).

3. **Section `x` (Referral award)**:
   - No direct policy linkage to the facts. Its inclusion is untested and may depend on unobserved conditions (e.g., referrals, company defaults).

4. **Section `b` (Onboarding contact)**:
   - Required only when `support_requested = true`, as per the trajectory evidence. Its inclusion in other cases remains untested.

## Excluded Sections
- **`c` (Training schedule)**: Excluded if `cohort_training = false`.
- **`d` (Equipment handover)**: Excluded if `company_equipment = false`.
- **`f` (Remote access)**: Excluded if `normally_remote = false`.

## Final Notes
- Prioritize `a`, `b`, `c`, `d`, `e`, and `f` based on explicit facts.
- Avoid untested sections like `x` and `y` unless policy exceptions apply.
- Submit only when all required sections are added exactly once.
```