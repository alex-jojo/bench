name: ol10-policy
description: Complete onboarding letter tasks using the instance policy.

# Onboarding letter

## Applicability rules
Use the instance's recorded evidence.

## Procedure
Read the current task, apply the policy, and use the available tools to finish.

### Policy Rules
- Section a (position/start_date) and b (contact info) are always required
- Section c (training) is required only if cohort_training is true
- Section d (handover) is required only if company_equipment is true
- Section e (relocation) is required only if cross_city_move and support_requested are both true
- Section f (access slot) is required only if normally_remote is true

### Guardrails
- Do not include duplicate sections
- Check section inclusion against exact attribute conditions