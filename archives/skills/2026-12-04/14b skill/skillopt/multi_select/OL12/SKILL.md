

## Section Inclusion Policy
Evaluate each catalog section against the five attributes (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote) and work_order.flags using the company's fixed policy. A section is required if it matches at least one of the policy conditions defined in the reference sheet.

## Field Accuracy Rule
When writing a section, copy all field values directly from the work_order's reference data. Do not infer or modify values; use the exact strings provided in the reference.

## Submission Protocol
Only call submit() when the draft contains exactly one correct copy of every required section, in any order, with no duplicates.

## Flag-Section Mapping
Section inclusion depends on work order flags: training sections when cohort_training=true, relocation sections when support_requested=true, and access slot sections when normally_remote=true.
