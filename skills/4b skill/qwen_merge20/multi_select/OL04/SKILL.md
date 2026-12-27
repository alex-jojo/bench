

```markdown
# Onboarding Work Order Section Selection Skill

## Application Procedure
1. **Initialize** an empty draft of required section IDs.
2. **Evaluate** each fact against the catalog entries to determine required sections.
3. **Add** sections to the draft based on the following rules:
   - **Appointment (a)**: Required for onboarding processes (employee is new).
   - **Training schedule (c)**: Required if `cohort_training` is true.
   - **Equipment handover (d)**: Required if `company_equipment` is true.
   - **Relocation support (e)**: Required if `support_requested` is true and `cross_city_move` is true.
   - **Remote access (f)**: Required if `normally_remote` is true.
4. **Submit** the draft when it contains each required section exactly once.

## Conditional Rules
- **Appointment (a)**: Always required for new hires (employee is new).
- **Training schedule (c)**: Required only if `cohort_training` is true.
- **Equipment handover (d)**: Required only if `company_equipment` is true.
- **Relocation support (e)**: Required if `support_requested` is true **and** `cross_city_move` is true. If `support_requested` is false, this section is not required even if `cross_city_move` is true.
- **Remote access (f)**: Required if `normally_remote` is true. If `normally_remote` is false, this section is not required unless explicitly mandated by policy (uncertain).
- **Referral award (x)** and **Anniversary benefit (y)**: Not required unless explicitly supported by facts (e.g., referrals or anniversaries), which are not present in this case.

## Unresolved Cases
1. **Relocation support (e)**: Policy conflicts between requiring it when `support_requested` is true and `cross_city_move` is true, versus excluding it if `support_requested` is false. The policy does not clarify whether `cross_city_move` alone mandates relocation support.
2. **Remote access (f)**: Policy does not explicitly link `normally_remote` to this section. The inclusion of `f` when `normally_remote` is false remains untested.
3. **Referral award (x)** and **Anniversary benefit (y)**: No facts support their inclusion. These are untested possibilities under the current policy.
4. **Training schedule (c)**: Required if `cohort_training` is true, but some sources suggest it may be excluded if training is handled externally.

## Notes
- **Failed submissions** are treated as evidence against the inclusion of untested sections (e.g., `x`, `y`).
- **Overlapping rules** (e.g., `e` and `f`) are resolved based on explicit facts. If facts conflict, the policy is considered ambiguous and unresolved.
- **Company equipment (d)** is required only if `company_equipment` is true. Including it when `company_equipment` is false is an error.
```