---
name: ol03-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

Use the instance's recorded evidence.

Always include sections a (position/start date) and b (contact info). Include section f (access slot) when normally_remote is true. Map flags to sections:
- cohort_training → cohort_training_section
- cross_city_move → cross_city_move_section
- company_equipment → equipment_issue_section
- support_requested → relocation_support_section
- normally_remote → remote_work_section
Exclude all other sections unless explicitly mandated by policy. Include relocation sections only if cross_city_move is true and support_requested is true. Include cohort training section if cohort_training is true. Include company equipment section if company_equipment is true. Include remote work sections if normally_remote is true. Exclude sections when all relevant attributes are false.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Verify all required sections using the five flags and catalog requirements
2. Map fields directly from the reference sheet (e.g., relocation_contact = 'HR Support')
3. Validate field accuracy on first write for all included sections
4. Ensure no duplicate sections and correct section inclusion
5. Submit only after confirming all required sections are correctly appended


## References

For field mapping details, see field-mapping.md.