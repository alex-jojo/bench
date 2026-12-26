

## Section Inclusion Logic
Use the policy rules to evaluate each section against the five flags (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote). Include a section only if it matches the required flag conditions.

## Conditional Section Logic
Include additional sections based on work order flags:
- Section **c** (training details) when `cohort_training` is true
- Section **d** (handover info) when `cross_city_move` is true
- Section **e** (relocation details) when `support_requested` is true
- Section **f** (access slot) when `normally_remote` is true

## Data Integrity Rule
Always copy field values directly from the work order reference without modification. Never infer or alter values.

## Final Validation Check
Before submission, verify: 1) All required sections are included exactly once, 2) All field values match the work_order reference, and 3) No duplicate or extra sections exist.
