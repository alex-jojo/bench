# Onboarding Letter Section Inclusion Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate onboarding letter sections based on work order flags (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote) and reference data fields.

## Possible Strategies
1. Always include sections a (position/start date) and b (contact info)
2. Include section c (training details) if cohort_training is true
3. Include section d (handover method/date) if company_equipment is true
4. Include section e (relocation details) if cross_city_move or support_requested is true
5. Include section f (access slot) if normally_remote is true
6. Exclude sections not triggered by any attribute combinations

## Retrieved Lessons
- **onboarding-letter-section-inclusion-policy**: Provides the method to determine required sections based on work order attributes
- **multi-select-ol07-r09**: Confirms section y (benefit) is excluded when company_equipment is true
- **multi-select-ol07-r20**: Validates sections a and b are always required, and section e is triggered by support_requested
- **multi-select-ol07-r01**: Confirms section d is included when company_equipment is true
- **multi-select-ol07-r04**: Validates sections a, b, e, and f are conditionally included based on flags

## Execution Checklist
1. Verify work order flags: 
   - cohort_training: false
   - company_equipment: true
   - cross_city_move: false
   - support_requested: false
   - normally_remote: false

2. Apply section inclusion policy:
   - Always include sections a and b
   - Include section d because company_equipment is true
   - Exclude sections c, e, and f because their triggering flags are false

3. Write required sections with fields from reference data:
   - Section a: position="Office Coordinator", start_date="2027-01-25"
   - Section b: contact_name="Robin Hale", contact_email="robin.hale@example.org"
   - Section d: handover_method="courier delivery", handover_date="2027-01-22"

4. Submit when all required sections are correctly included

## Cautions
- Must ensure field values are copied directly from work order reference data
- Avoid including sections not triggered by attribute combinations (e.g., section y when company_equipment is true)
- Do not include duplicate sections
- Verify all required sections are present before submission

Current observations and environment feedback always override this skill.