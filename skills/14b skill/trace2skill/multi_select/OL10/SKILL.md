# Complete skill directory

## File SKILL.md

---
name: ol10-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

Use the instance's recorded evidence.

### Universal Requirements
- **a (Appointment)**: Always required for all onboarding work orders.
- **b (Onboarding contact)**: Always required.
- **y (Anniversary benefit)**: Always included regardless of facts.

### Conditional Requirements
- **d (Equipment handover)**: Required if `company_equipment` is true.
- **c (Training schedule)**: Required if `cohort_training` is true.
- **e (Relocation support)**: Required if `support_requested` is true **and** `cross_city_move` is true.
- **f (Remote access)**: Required if `normally_remote` is true.
- **x (Referral award)**: Never required.

## Procedure

1. Immediately add mandatory sections **a** (Appointment) and **b** (Onboarding contact).
2. Evaluate conditional sections using the five facts:
   - **d** if `company_equipment` = true
   - **c** if `cohort_training` = true
   - **e** if `support_requested` = true **and** `cross_city_move` = true
   - **f** if `normally_remote` = true
3. Skip sections with no fact basis (e.g., **x**).
4. Always include **y** (Anniversary benefit) as a fixed template.
5. Verify all required sections are added exactly once before submission.

- See [applicability-evidence](references/applicability-evidence.md) for detailed fact-to-section mapping examples.

## File references/applicability-evidence.md

```markdown
# Fact-to-Section Mapping Examples

## Mandatory Checks
- **a (Appointment)**: Always required
- **b (Onboarding contact)**: Always required
- **y (Anniversary benefit)**: Always included

## Conditional Examples
- **d (Equipment handover)**: Required when company_equipment=true
- **e (Relocation support)**: Required when support_requested=true AND cross_city_move=true
- **f (Remote access)**: Required when normally_remote=true
- **c (Training schedule)**: Required when cohort_training=true
- **x (Referral award)**: Never applicable
```

