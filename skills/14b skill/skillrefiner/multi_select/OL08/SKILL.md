---
name: ol08-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

Use the instance's recorded evidence.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

### Policy Rules

1. **Mandatory Sections**: Always include sections **a** (position/start date) and **b** (contact info) unconditionally.
2. **Conditional Sections**:
   - Include **e** (relocation details) if **cross_city_move=true** OR **support_requested=true**.
   - Include **c** (training details) if **cohort_training=true**.
   - Include **f** (remote setup) if **normally_remote=true**.
   - Include **d** (equipment issuance) if **company_equipment=true**.
3. **Validation Guardrails**:
   - Verify all field values strictly match the reference sheet and current work order.
   - Each required section must be written exactly once; duplicates disqualify the submission.
   - Exclude sections not explicitly required by the above rules, even if attributes are true.