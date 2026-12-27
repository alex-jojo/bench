---
name: ol02-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

Use the instance's recorded evidence.

Use the instance's recorded evidence.

- Always add sections a (Appointment), b (Onboarding contact), x (Referral award), and y (Anniversary benefit).
- If cohort_training is true, add section c (Training schedule).
- If company_equipment is true, add section d (Equipment handover).
- If support_requested is true, add section e (Relocation support).
- If cross_city_move is true, add section e (Relocation support) and section a (Appointment).
- If normally_remote is true, add section f (Remote access).
- If support_requested is false, add section x (Referral award) and section e (Relocation support) when cross_city_move is true.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Verify all facts (cohort_training, company_equipment, support_requested, normally_remote, cross_city_move).
2. Apply sections based on the applicability rules above.
3. Use the available tools to finalize the selection, ensuring no duplicates or missing required IDs.
4. Always include sections a, b, x, y as per policy.
5. Check for policy exceptions (e.g., remote access (f) may apply regardless of normally_remote: false).
