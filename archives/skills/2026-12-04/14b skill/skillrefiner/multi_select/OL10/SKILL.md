---
name: ol10-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

Use the instance's recorded evidence. Sections are included if their triggering flag(s) are true or if their required reference fields are present, and excluded if neither condition is met. When company_equipment is true, include equipment issuance section; when cohort_training is true, include training session details; when support_requested is true, include relocation support section. Sections a (position/start date) and b (contact details) are always required. Section e (relocation details) is required if cross_city_move is true. Sections d (equipment handover) and f (access slot) are required if company_equipment is true. When cohort_training is true, include position/start date (a), contact details (b), and training information (c) sections. Include relocation details (e) only if cross_city_move is true. Exclude sections when their triggering flags are false and no reference fields are present.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.