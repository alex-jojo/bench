# Complete skill directory

## File SKILL.md

---
name: ol12-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

Check each catalog entry against these conditions:
- **a** (Appointment): Always required
- **b** (Onboarding contact): Always required
- **c** (Training schedule): Required if `cohort_training` is true
- **d** (Equipment handover): Required if `company_equipment` is true
- **e** (Relocation support): Required if `support_requested` is true OR `cross_city_move` is true
- **f** (Remote access): Required if `normally_remote` is true
- **x** (Referral award): Required if `cohort_training` is true OR (`support_requested` is true AND `cross_city_move` is true)
- **y** (Anniversary benefit): Required if `cross_city_move` is true AND `normally_remote` is true

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

### Validation Steps
1. For each candidate section, verify it matches the applicability conditions above
2. Cross-check with the five facts in the work order
3. Skip sections with no applicable fact conditions (x, y) unless explicitly required
4. Only add sections where the policy explicitly requires them based on the facts
5. Verify no sections are added without explicit fact-based justification

Validation checkpoints:
1. Cross-reference each added section with the applicability rules
2. Reject sections not explicitly required by the policy
3. Verify `company_equipment` and `support_requested` flags before adding d or e
4. Consult [references/applicability-evidence.md](references/applicability-evidence.md) for detailed section eligibility criteria


## File references/applicability-evidence.md

```markdown
# Section-Fact Mapping Evidence

## Required Conditions

| Section | Fact Condition |
|---------|----------------|
| a (Appointment) | Always required |
| b (Onboarding contact) | Always required |
| c (Training schedule) | cohort_training = true |
| d (Equipment handover) | company_equipment = true |
| e (Relocation support) | support_requested = true OR cross_city_move = true |
| f (Remote access) | normally_remote = true |
| x (Referral award) | cohort_training = true OR (support_requested = true AND cross_city_move = true) |
| y (Anniversary benefit) | cross_city_move = true AND normally_remote = true |
```

