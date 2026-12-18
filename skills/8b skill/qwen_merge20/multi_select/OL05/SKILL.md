

```markdown
# Onboarding Section Selection Skill

## Application Procedure
1. Add **a (Appointment)** first (always required).
2. Check the five facts and add sections based on the following rules:
   - **c (Training schedule)** if `cohort_training` is true.
   - **d (Equipment handover)** if `company_equipment` is false.
   - **e (Relocation support)** if `support_requested` is true.
   - **f (Remote access)** if `normally_remote` is false.
3. Submit after adding all required sections.

## Conditional Rules
- **a (Appointment)** is always required.
- **c (Training schedule)** is required when `cohort_training` is true.
- **d (Equipment handover)** is required when `company_equipment` is false.
- **e (Relocation support)** is required when `support_requested` is true.
- **f (Remote access)** is required when `normally_remote` is false.

## Unresolved Cases
- **x (Referral award)** and **y (Anniversary benefit)** were added in the trajectory but lack explicit policy conditions. Their inclusion may depend on untested factors (e.g., employee start date, role-specific policies) or could be defaults. The evidence does not rule out alternative explanations for their inclusion.

## Notes
- Conflicts between rules (e.g., `company_equipment` true/false for d, `normally_remote` true/false for f) are resolved based on the observed instance's fact values.
- Sections **x** and **y** are not tied to any stated conditions and remain unresolved.
```