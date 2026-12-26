---
name: ol12-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

Use the instance's recorded evidence.

Always include:
- a (Appointment)

Add based on facts:
- e (Relocation support) if `support_requested` is true (overrides other factors)
- d (Equipment handover) if `company_equipment` is true
- c (Training schedule) if `cohort_training` is true
- f (Remote access) if `normally_remote` is true
- b (Onboarding contact) if `normally_remote` is true
- x (Referral award) if `support_requested` is true
- y (Anniversary benefit) if `cross_city_move` is true
Never add x or y unless explicitly stated in the request.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Add **a** (Appointment) first.
2. Check if `support_requested` is true: add **e** (Relocation support) and **x** (Referral award).
3. Add **d** (Equipment handover) if `company_equipment` is true.
4. Add **c** (Training schedule) if `cohort_training` is true.
5. Add **f** (Remote access) and **b** (Onboarding contact) if `normally_remote` is true.
6. Add **y** (Anniversary benefit) if `cross_city_move` is true.
7. Submit only when all required sections are included exactly once, prioritizing sections with immediate rewards (e.g., **a**, **e**) and hidden dependencies (e.g., **x**, **y**).
