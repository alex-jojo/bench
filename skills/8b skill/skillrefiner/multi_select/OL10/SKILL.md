name: ol10-policy
description: Complete onboarding letter tasks using the instance policy.

# Onboarding letter

## Applicability rules

Use the instance's recorded evidence.

### Required sections
1. Always include sections a (position/start date) and b (contact info) regardless of attributes.
2. Include section c (training details) if cohort_training is true.
3. Include section d (handover details) if company_equipment is true.
4. Include section e (relocation support) if cross_city_move or support_requested is true.
5. Include section f (access slot) if normally_remote is true.
6. Exclude section x (referral code) unless cohort_training or cross_city_move is true.

### Guardrails
- Check for duplicate sections before writing
- Only include sections explicitly tied to their triggering attributes
- Do not assume attribute interactions beyond direct matches

Procedure
Read the current task, apply the policy, and use the available tools to finish.