# Complete skill directory

## File SKILL.md

---
name: ol02-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

Use the instance's recorded evidence.

### Section Requirements
- **a (Appointment)**: Always required for all new hires.
- **b (Onboarding contact)**: Always required for onboarding.
- **e (Relocation support)**: Required when `cross_city_move = true` AND `support_requested = true`.
- **d (Equipment handover)**: Required when `company_equipment = true`.
- **f (Remote access)**: Required when `normally_remote = true`.
- **x (Referral award)/y (Anniversary benefit)**: Never apply unless explicitly triggered by facts (none are in this task).

### Fact-Based Validation
Each catalog entry must be independently evaluated against the five defined facts (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote). Sections should only be added if there is a direct dependency on one or two of these facts as per the policy.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. For each catalog entry, check if it is explicitly required by the five facts in the work order. Do not assume requirements based on section names.
2. Use the section-fact mapping in [applicability-evidence.md](references/applicability-evidence.md) to validate dependencies.
3. When `normally_remote = true`, always add section f ('Remote access') as it governs remote work setup.
4. Add sections only when their triggering fact(s) are explicitly true (e.g., e requires both `cross_city_move = true` AND `support_requested = true`).
5. Reject sections with no factual basis (e.g., x/y without referrals/anniversaries).
6. Before submission, ensure the draft contains every required section exactly once, using the policy's exact conditions to confirm completeness.


## File references/applicability-evidence.md

```markdown
# Section-Fact Mapping

| Section ID | Section Name         | Triggering Fact                              |
|------------|----------------------|----------------------------------------------|
| a          | Appointment          | Always applies                               |
| b          | Onboarding contact   | Always applies                               |
| c          | Training schedule    | cohort_training = true                       |
| d          | Equipment handover   | company_equipment = true                     |
| e          | Relocation support   | cross_city_move = true AND support_requested = true |
| f          | Remote access        | normally_remote = true                       |
| x          | Referral award       | Never applies                                |
| y          | Anniversary benefit  | Never applies                                |
```

