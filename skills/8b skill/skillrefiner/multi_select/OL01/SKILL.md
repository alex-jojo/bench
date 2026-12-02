ol01-policy

# Onboarding letter

## Applicability rules

Use the instance's recorded evidence. Always include sections 'a' (position/start_date) and 'b' (contact details) unconditionally. Include section 'c' (training details) only if cohort_training is true. Include section 'e' (relocation details) only if cross_city_move is true AND support_requested is true. Include section 'f' (remote access) only if normally_remote is true AND cohort_training is false. Verify all field values match exact reference data.

## Procedure

Read the current task, apply the policy, and use the available tools to finish. Check for duplicate section IDs before writing. Validate section 'f' requires cohort_training: false and normally_remote: true with access_slot dates matching relocation_deadline.