

```markdown
# Onboarding Section Selection Skill

## Application Procedure

1. **Add "Appointment" (a)**: Always required for onboarding, as implied by the employee's start date and need for coordination.
2. **Add "Training schedule" (c)**: Required if `cohort_training` is true.
3. **Add "Equipment handover" (d)**: Required if `company_equipment` is true.
4. **Add "Relocation support" (e)**: Required if `support_requested` is true or `cross_city_move` is true. **Note**: Conflicting evidence exists; some sources suggest e is required only when `support_requested` is true, while others indicate it is required when `cross_city_move` is true. This remains unresolved.
5. **Add "Remote access" (f)**: Required if `normally_remote` is true.

## Conditional Rules

- **a (Appointment)**: Always added.
- **c (Training schedule)**: Added if `cohort_training` is true.
- **d (Equipment handover)**: Added if `company_equipment` is true.
- **e (Relocation support)**: Added if `support_requested` is true or `cross_city_move` is true. **Unresolved**: Policy may require e only when `support_requested` is true, or when `cross_city_move` is true. No definitive rule resolves this conflict.
- **f (Remote access)**: Added if `normally_remote` is true.

## Unresolved Cases

- **e (Relocation support)**: Uncertain whether it is required when `support_requested` is true but `cross_city_move` is false. Some sources suggest e is required based on `support_requested`, while others imply it is required based on `cross_city_move`. This conflict remains unresolved.
- **x (Referral award)** and **y (Anniversary benefit)**: Not required by the facts. No evidence links these sections to the employee's conditions, and they are untested in all sources.

## Policy Notes

- Sections must be added **only** if they are explicitly required by the facts or unambiguously mandated by the policy. Untested sections (e.g., x, y) must be excluded.
- Conflicts between facts and policy (e.g., e's applicability) must be resolved by checking which condition applies in the current scenario. If both conditions are true, e is required. If one is false, the policy may still require it based on the other condition.
- The policy does not require sections based on assumptions beyond the five defined facts. For example, remote access is not required for on-site workers unless explicitly stated.
```