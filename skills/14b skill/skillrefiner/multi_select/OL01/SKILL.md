---
name: ol01-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

Use the instance's recorded evidence.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

**Policy Rules:**
1. **Mandatory sections:** Always include sections a (position/start date) and b (contact info).
2. **Conditional sections:**
   - Include section c (training details) **if** `cohort_training=true`.
   - Include section e (relocation details) **only if** both `cross_city_move=true` **and** `support_requested=true`.
   - Include section f (access slot) **if** `normally_remote=true`.
3. **Equipment exclusion:** Exclude equipment-related sections when `company_equipment=false`.
4. **Guardrails:**
   - When `company_equipment=true`, include equipment_details section.
   - When `support_requested=true`, include relocation_support section **only if** `cross_city_move=true`.
   - Do not include referral_code (x) or other unlinked sections.