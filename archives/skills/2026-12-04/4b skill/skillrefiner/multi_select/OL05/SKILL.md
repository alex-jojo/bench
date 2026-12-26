---
name: ol05-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

Use the instance's recorded evidence.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

### Policy Rules
- Always include section a (position/start date) regardless of flags
- Include section b (contact info) when support_requested is true
- Include section f (access slot) when normally_remote is false
- Exclude relocation sections (d/e) when cross_city_move is false
- Exclude training sections (e) when cohort_training is false
- Include section c (training) when cohort_training is true
- Include section d (handover details) when cross_city_move is true
- When cross_city_move is true and support_requested is false, handover_method must be 'courier delivery'
- Check all five attributes (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote) against each section's policy requirements before including it

### Tool Guardrails
- Do not include duplicate sections
- Only write sections when their policy conditions are explicitly met
- Use reference sheet values for all sections
