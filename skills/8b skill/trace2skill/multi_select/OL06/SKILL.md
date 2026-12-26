# Complete skill directory

## File SKILL.md

---
name: ol06-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

Use the instance's recorded evidence.

Add these conditions:
- Section a (Appointment) required if cross_city_move=true
- Section b (Onboarding contact) required if support_requested=true
- Section c (Training schedule) required if cohort_training=true
- Section d (Equipment handover) required if company_equipment=true
- Section e (Relocation support) required if support_requested=true AND cross_city_move=true
- Section f (Remote access) required if normally_remote=true
- Sections x (Referral award) and y (Anniversary benefit) are never required

## Procedure
Read [Applicability Evidence](references/applicability-evidence.md) for detailed requirements.

Read the current task, apply the policy, and use the available tools to finish.

1. Verify facts in this order: cross_city_move → company_equipment → normally_remote → cohort_training → support_requested
2. Add sections only when conditions are explicitly met (e.g., company_equipment=true for d)
3. Exclude sections not listed in the rules (e.g., x, y)
4. Validate against the catalog's exact requirements before tool calls


## File references/applicability-evidence.md

## Section Requirements

| Section | Required When |
|--------|-------------|
| a | cross_city_move = true |
| b | support_requested = true |
| c | cohort_training = true |
| d | company_equipment = true |
| e | support_requested = true AND cross_city_move = true |
| f | normally_remote = true |

Note: Always validate facts before adding sections. Relocation support (e) requires both support_requested and cross_city_move to be true.

