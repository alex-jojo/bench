Onboarding letter

## Applicability rules
Evaluate all five attributes (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote) for each section's inclusion. Only append sections explicitly required by the current attribute configuration as defined in the reference sheet.

## Procedure
1. Always include sections a (position/start_date) and b (contact details) unconditionally.
2. Include section d (company equipment) if company_equipment is true.
3. Include section e (relocation details) if support_requested is true, regardless of cross_city_move status.
4. Include section f (access slot) if normally_remote is false or cohort_training is true.
5. Include section c (training details) when cohort_training=true, company_equipment=true, and normally_remote=true.
6. Exclude cross_city_move-related sections if support_requested=false, even if cross_city_move=true.
7. Verify exact field value matching against reference data for all sections before writing.
8. Skip sections not triggered by the above conditions.