# Onboarding letter

## Applicability rules
Use the instance's recorded evidence.

## Procedure
Read the current task, apply the policy, and use the available tools to finish.

### Policy
- Always include sections a (position/start date) and b (contact info)
- Include section c (training) when cohort_training is true
- Include section d (handover) when cross_city_move is true
- Include section e (relocation) when cross_city_move is true or support_requested is true
- Include section f (access slot) when normally_remote is true
- Exclude all other sections unless explicitly required by flag combinations
- No duplicate sections allowed

### Field Mapping
- Section a: position=[value], start_date=[value]
- Section b: name=[value], email=[value], phone=[value]
- Section c: training_date=[value], location=[value]
- Section d: handover_date=[value], contact=[value]
- Section e: deadline=[value], contact=[value]
- Section f: access_slot=[value]