

## Submission Check
Only submit when all required sections are present with correct field values. Verify no extra sections exist before final submission.

## Field Validation Rule
Verify field values match work_order reference. For example:
- 'access_slot' must use the exact value from reference
- 'training_date' must match the reference's date format
Always confirm field values align with the work_order's reference data before writing.

## Section Exclusion Rule
Never include sections not specified in the policy. Common errors include adding sections 'x', 'y', or 'z' when they are not required. Check the draft before appending to avoid duplicates.

## Section Selection Rule
When choosing sections, evaluate the five flags (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote). Each section is required if it matches **at least one** of the following:
1. `cross_city_move` is true → include relocation-related sections
2. `support_requested` is true → include relocation support sections
3. `company_equipment` is true → include equipment sections
4. `normally_remote` is true → include remote work sections
5. `cohort_training` is true → include training sections
Always verify that a section's fields match the work_order's reference data before writing.
