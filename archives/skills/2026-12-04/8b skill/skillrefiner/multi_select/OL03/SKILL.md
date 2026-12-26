name: ol03-policy
description: Complete onboarding letter tasks using the instance policy.

# Onboarding letter

## Applicability rules

Use the instance's recorded evidence. Always include sections 'a' (position/start_date) and 'b' (contact details) regardless of attribute values. Include section 'c' (training details) only when cohort_training is true. Include section 'd' (handover) only when cross_city_move is true. Include section 'e' (relocation support) only when support_requested is true. Include section 'f' (remote setup) only when normally_remote is true. Exclude sections when their corresponding attribute conditions are false. Do not include sections unless explicitly tied to at most two of the five attributes. Check for duplicate sections before writing.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.