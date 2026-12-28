---
name: ol05-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Rules
- If cohort_training is true, add section c (Training schedule).
- If company_equipment is false, add section d (Equipment handover).
- If cross_city_move is false, add section a (Appointment).
- If support_requested is true and cross_city_move is false, add section e (Relocation support).
- If normally_remote is false, add section f (Remote access).
- If cross_city_move is true and support_requested is true, add section e (Relocation support).
- If support_requested is false, exclude section e (Relocation support).
- If company_equipment is true, add section d (Equipment handover).
- If normally_remote is true, add section f (Remote access).
- If cohort_training is false, exclude section c (Training schedule).
- If cross_city_move is true and support_requested is false, exclude section e (Relocation support).

## Applicability rules
Use the instance's recorded evidence.
---