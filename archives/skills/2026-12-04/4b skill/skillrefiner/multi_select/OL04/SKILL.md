---
name: ol04-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

Use the instance's recorded evidence and these policy rules:

1. Always include sections a (position/start date) and b (contact info)
2. Include section c (training) when cohort_training is true
3. Include section e (relocation) when cross_city_move is true AND support_requested is true
4. Include section f (access slot) when normally_remote is true
5. Exclude section d (equipment) when company_equipment is false
6. Relocation sections (d, e) are required if cross_city_move is true, regardless of support_requested status
7. No section may be duplicated in the draft
8. Only include sections explicitly tied to at least one of the five attributes (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote)

## Procedure

Read the current task, apply the policy, and use the available tools to finish.
