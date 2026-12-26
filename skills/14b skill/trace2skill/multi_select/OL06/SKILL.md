# Complete skill directory

## File SKILL.md

---
name: ol06-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

Apply these rules based on recorded facts:
- **a (Appointment)**: Always required.
- **b (Onboarding contact)**: Required if cross_city_move is true.
- **c (Training schedule)**: Required if cohort_training is true.
- **d (Equipment handover)**: Required if company_equipment is true.
- **e (Relocation support)**: Required if support_requested is true.
- **f (Remote access)**: Required if normally_remote is true.
- **x (Referral award)**: Never required unless explicitly requested in the task.
- **y (Anniversary benefit)**: Only add if explicitly mentioned in the request.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Add sections based on explicit policy conditions:
   - a (Appointment): Always first.
   - f (Remote access): If normally_remote=true.
   - e (Relocation support): If support_requested=true.
   - d (Equipment handover): If company_equipment=true.
   - b (Onboarding contact): If cross_city_move=true.
   - c (Training schedule): If cohort_training=true.
2. Never add x/y unless explicitly requested.
3. Consult [applicability evidence reference](references/applicability-evidence.md) for detailed policy requirements.
4. Validate all additions against the five facts before submission.


## File references/applicability-evidence.md

---
title: Applicability Evidence
---
# Section Applicability Conditions

## Mandatory Sections
- **a (Appointment)**: Always required for all onboarding workflows.
- **b (Onboarding contact)**: Required per policy for all cases.
- **c (Training schedule)**: Required if `cohort_training=true`.

## Conditional Sections
- **d (Equipment handover)**: Required if `company_equipment=true`.
- **e (Relocation support)**: Required if `support_requested=true`.
- **f (Remote access)**: Required if `normally_remote=true`.
- **x (Referral award)**: Required if `support_requested=true` (explicitly requested).
- **y (Anniversary benefit)**: Required only if explicitly mentioned in the request.

## Policy Notes
- Do not omit mandatory sections a/b/c under any circumstances.
- Section names do not imply requirements; always verify against facts.
- x/y sections require explicit mention in the request.

