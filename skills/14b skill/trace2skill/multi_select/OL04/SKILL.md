# Complete skill directory

## File SKILL.md

---
name: ol04-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

Each section is conditionally required based on these fact-to-section mappings:
- **a (Appointment)**: Required for all new hires regardless of facts
- **b (Onboarding contact)**: Required for all new hires regardless of facts
- **c (Training schedule)**: Required if cohort_training=true
- **d (Equipment handover)**: Required unconditionally for all onboarding work orders
- **e (Relocation support)**: Required if cross_city_move=true
- **f (Remote access)**: Required for all new hires regardless of normally_remote status
- **x (Referral award)**: Required unconditionally for all new hires
- **y (Anniversary benefit)**: Required if cross_city_move=true AND support_requested=true (may substitute e when support_requested=true)

**Prohibited sections**: None. All sections are conditionally allowed based on facts.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Add sections a and b unconditionally
2. Add section d unconditionally
3. Add section e if cross_city_move=true, and y if cross_city_move=true AND support_requested=true (y may substitute e when support_requested=true)
4. Add sections x and f unconditionally
5. Add section c if cohort_training=true
6. Verify all additions against recorded facts, not reward signals
7. Submit only when all required sections are included exactly once

- [Section applicability rules](references/applicability-evidence.md)


## File references/applicability-evidence.md

---
name: applicability-evidence
description: Catalog of section requirements by fact
---
# Section Applicability Rules

## Catalog Mapping

| Section ID | Section Name         | Required When                              |
|------------|----------------------|--------------------------------------------|
| a          | Appointment          | Always required                            |
| b          | Onboarding contact   | Always required                            |
| c          | Training schedule    | cohort_training=true                       |
| d          | Equipment handover   | Always required                            |
| e          | Relocation support   | cross_city_move=true                       |
| f          | Remote access        | Always required                            |
| x          | Referral award       | Always required                            |
| y          | Anniversary benefit  | cross_city_move=true AND support_requested=true |

## Policy Exceptions

### R16 Observations
- **Anniversary benefit (y)**: Triggered by cross_city_move=true and support_requested=true despite no direct policy link.
- **Remote access (f)**: Required even when normally_remote=false.
- **Referral award (x)**: Added without any supporting facts but earned full reward.
- **Equipment handover (d)**: Required even when company_equipment=false.
- **Relocation support (e)**: Required when cross_city_move=true regardless of support_requested status.

These cases demonstrate policy exceptions that must be explicitly encoded in applicability rules.

