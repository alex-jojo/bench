ol08-policy

# Onboarding letter

## Applicability rules

Use the instance's recorded evidence.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

### Section inclusion policy

1. **Always include**: sections a (position/start_date) and b (contact details)
2. **Conditional inclusion**: 
   - Include section e (relocation details) if cross_city_move OR support_requested is true
   - Include section d (handover details) if company_equipment is true
   - Include section f (access slot) if normally_remote is true
   - Include section c (training info) if cohort_training is true
3. **Explicit exclusions**: 
   - Exclude section x (referral code) when cross_city_move, support_requested, and normally_remote are all true
   - Prevent duplicate sections by checking draft before writing

### Validation rules

- Verify section f's date field matches reference data format
- Ensure all required sections have complete fields
- Do not include sections not covered by above rules