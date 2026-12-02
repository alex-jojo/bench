---
name: ol10-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

Use the instance's recorded evidence.

Map flags to sections:
- cohort_training → section 'a' (training details)
- company_equipment → section 'c' (equipment info)
- cross_city_move → section 'e' (relocation details)
- support_requested → section 'd' (relocation support)
- normally_remote → section 'f' (access slot)
Always-required sections: section 'b' (contact info) and section 'g' (employee details)

Check for section uniqueness: only include each section once. Include section 'e' always, section 'd' if support_requested is true, and section 'f' if normally_remote is true.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Verify all five attributes (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote) to determine required sections.
2. Include always-required sections (b, g) and sections mapped by true attributes.
3. Use reference sheet for field values once sections are determined.
4. Verify each section's fields match the reference sheet for accuracy.
5. Submit only after confirming all required sections are correctly appended with accurate fields and no duplicates exist.
