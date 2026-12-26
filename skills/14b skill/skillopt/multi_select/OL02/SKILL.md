

## Section Dependency Rules

- **a (Appointment)**: Always required.
- **b (Onboarding contact)**: Required if `cross_city_move` is true.
- **c (Training schedule)**: Required if `cohort_training` is true.
- **d (Equipment handover)**: Required if `company_equipment` is true.
- **f (Remote access)**: Required if `normally_remote` is true.
- **e (Relocation support)**: Not required when `support_requested` is false, even if `cross_city_move` is true.

## Submission Constraints

- Only required sections (a, b, c, d, f) should be added. Sections x and y are never required.
- Each required section must be added exactly once. Missing or duplicate sections fail the task.
