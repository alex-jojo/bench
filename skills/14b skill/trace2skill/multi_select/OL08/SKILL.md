# Complete skill directory

## File SKILL.md

---
name: ol08-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

Check each fact against these rules:
- support_requested=true → add section e (Relocation support)
- cohort_training=true → add section c (Training schedule)
- company_equipment=true → add section d (Equipment handover)
- normally_remote=true → add section f (Remote access)
- cross_city_move=true → add section b (Onboarding contact)
- Sections x (Referral award) and y (Anniversary benefit) are never required.
Always verify against the catalog before adding sections.

- Refer to [references/applicability-evidence.md](references/applicability-evidence.md) for exact conditions.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.


### Validation Steps
1. Evaluate each catalog entry against the five facts (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote) using the policy definitions.
2. Add sections only when their conditions are explicitly met (e.g., company_equipment=true → section d).
3. Ensure required sections (a, b) are included even if not fact-dependent.
4. Ignore sections with no fact basis (e.g., x, y) despite accidental rewards.
5. Verify draft contains all required sections before submission.


## File references/applicability-evidence.md

```markdown
# Section Applicability Conditions

## Required Conditions:
- **a (Appointment)**: Always required
- **b (Onboarding contact)**: Always required
- **c (Training schedule)**: Required if cohort_training = true
- **d (Equipment handover)**: Required if company_equipment = true
- **e (Relocation support)**: Required if support_requested = true
- **f (Remote access)**: Required if normally_remote = true
- **x (Referral award)**: Never required
- **y (Anniversary benefit)**: Never required
```

