---
name: ol02-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

Use the instance's recorded evidence.

### Fact-to-section mappings
1. **cohort_training=true** → Add section c (Training schedule)
2. **support_requested=true** or **cross_city_move=true** → Add section e (Relocation support)
3. **company_equipment=true** → Add section d (Equipment handover)
4. **normally_remote=true** *and* **company_equipment=false** → Add section f (Remote access)
5. **Never add** sections x (Referral award) or y (Anniversary benefit) under any conditions

### Core sections
- **a (Appointment)**: Always required
- **b (Onboarding contact)**: Always required
- **c (Training schedule)**: Always required

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Add core sections **a**, **b**, and **c** first.
2. Check **support_requested** or **cross_city_move** for **e**.
3. Add **d** if **company_equipment=true**.
4. Add **f** only if **normally_remote=true** and **company_equipment=false**.
5. Systematically validate all conditions against the five facts (cohort_training, company_equipment, cross_city_move, normally_remote, support_requested).
6. Reject any section that doesn't match exact policy conditions.
7. Final check: ensure x/y are omitted and no duplicates exist
