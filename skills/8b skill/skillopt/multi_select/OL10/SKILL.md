

## Conditional section inclusion
Add sections based on flag values:
- Include section 'c' if cohort_training is true
- Include section 'e' if cross_city_move or support_requested is true
- Include section 'f' if normally_remote is true

## Duplicate Check Rule
Before appending a section, verify it does not already exist in the draft. If duplicate, skip the write operation.

Verify no extra or duplicate sections are added to the draft to maintain compliance with required structure.

Populate fields using reference data from the work_order dictionary to ensure accuracy.
