

```markdown
# Onboarding Section Selection Skill

## Application Procedure
1. Start with an empty draft.
2. Add sections one by one based on the following rules.
3. Submit when all required sections are added exactly once.

## Conditional Rules
- **Always include**:
  - `a` (Appointment) - Required for all onboarding processes.
  - `b` (Onboarding contact) - Required for all onboarding processes.

- **Include if condition is true**:
  - `c` (Training schedule) - Required when `cohort_training = true`.
  - `d` (Equipment handover) - Required when `company_equipment = true`.
  - `e` (Relocation support) - Required when `cross_city_move = true` (regardless of `support_requested`).
  - `f` (Remote access) - Required when `normally_remote = true`.

- **Exclude unless explicitly tied to a fact**:
  - `x` (Referral award) - No policy linkage to the given facts.
  - `y` (Anniversary benefit) - No policy linkage to the given facts.

## Unresolved Cases
1. **Section e (Relocation support)**: 
   - Conflicting evidence suggests `cross_city_move = true` triggers inclusion, but `support_requested = true` may override this. However, trajectory evidence (e.g., R04) shows `e` was added when `cross_city_move = true` and `support_requested = false`, implying `cross_city_move` is the primary condition. This remains unresolved for cases where `support_requested` is false but `cross_city_move = true`.

2. **Section f (Remote access)**: 
   - Policy ambiguity: `normally_remote = true` is a clear trigger, but `normally_remote = false` may still require `f` in some contexts (e.g., on-site roles with remote access needs). No definitive rule exists for this scenario.

3. **Sections x and y**: 
   - Included in some trajectories (e.g., R01, R08) without explicit policy linkage. These are considered untested and should be excluded unless additional facts (e.g., referral programs, anniversary eligibility) are provided.

## Notes
- **Precedence**: `cross_city_move = true` overrides `support_requested = false` for `e`.
- **Output Requirements**: Submit only when all required sections are added exactly once. Duplicates or missing sections fail the task.
```