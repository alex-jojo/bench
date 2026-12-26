---
name: ol12-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

Use the instance's recorded evidence.

Evaluate each section against the five attributes:
- **cohort_training**: Include [section ID] if cohort_training is true
- **company_equipment**: Include [section ID] if company_equipment is true
- **cross_city_move**: Include [section ID] if cross_city_move is true or support_requested is true
- **support_requested**: Include [section ID] if support_requested is true
- **normally_remote**: Include [section ID] if normally_remote is true

### Section c (Training Session)
- Required when cohort_training is true

### Section e (Relocation)
- Required when cross_city_move is true or support_requested is true

### Section g (Remote Work)
- Required when normally_remote is true

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Verify all five attributes (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote)
2. For each true attribute, append required sections using write_section:
   - cohort_training → section c (training_date: 2027-10-18 14:00 UTC)
   - company_equipment → section f (access_slot: 2027-12-06 09:30 UTC, referral_code: 'XYZ123')
   - cross_city_move → section e (relocation_support_details: 'Moving to New York')
   - support_requested → section e (relocation_support_details: 'Relocation assistance requested')
   - normally_remote → section g (remote_work_policy: 'Hybrid work allowed')
3. Validate each section's fields against the reference material. For section f, use the reference date '2027-12-06 09:30 UTC'.
4. Ensure all required sections are included based on attribute values before submitting.
