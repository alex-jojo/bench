---
name: ol02-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

Use the instance's recorded evidence.  
**Policy evaluation steps:**  
1. Check for duplicate sections before appending (guardrail: if draft contains section ID, reject write_section call)  
2. For relocation sections (d/e): include when cross_city_move is true (regardless of support_requested status)  
3. For section f: enforce access_slot field value matches reference (2027-11-29 11:00 UTC) when section is included  

## Procedure

Read the current task, apply the policy, and use the available tools to finish.
