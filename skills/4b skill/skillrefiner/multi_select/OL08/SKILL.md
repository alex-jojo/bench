# Onboarding letter

## Applicability rules
Use the instance's recorded evidence.

## Procedure
Read the current task, apply the policy, and use the available tools to finish.

### Policy

1. Always include sections a (position/start date) and b (contact info)
2. Include section e (relocation) when:
   - cross_city_move is true (regardless of support_requested)
   - or support_requested is true
3. Include section f (access slot) when normally_remote is true
4. Include section d (handover) when cross_city_move is true
5. Include section c (referral code) when company_equipment is true
6. Include section g (training) when cohort_training is true

### Enforcement
- Field values must strictly match reference data
- Duplicate sections are prohibited
- All required sections must be included exactly once
- Section e is required only if cross_city_move is true or support_requested is true