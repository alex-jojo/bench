# Onboarding letter

## Applicability rules
Use the instance's recorded evidence and reference data to determine section inclusion. Sections are required if their fields are present in the work order and reference data, regardless of flag values. Flags only affect sections with explicit conditional rules.

## Procedure
Read the current task, apply the policy, and use the available tools to finish.

### Policy Rules
1. Always include sections a (position/start_date) and b (contact details) regardless of attributes.
2. Include sections if their attribute conditions are true (e.g., cohort_training: true for training sections).
3. Section e (relocation_contact) is required when cross_city_move: true, regardless of support_requested.
4. Section d (relocation info) is required when cross_city_move: true, regardless of support_requested.
5. Validate all section fields against reference data before including.
6. Prevent duplicate sections by checking draft before writing.

### Section Mapping
- Section f (access_slot): require access_slot field to match reference data.
- Section g/h: define explicit flag combinations (e.g., company_equipment: true and cross_city_move: true).