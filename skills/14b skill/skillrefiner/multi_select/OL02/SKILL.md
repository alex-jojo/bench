---
name: ol02-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

Use the instance's recorded evidence to determine required sections.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

## Section Conditions

### Required Sections
- **a (Appointment)**: Always required based on consistent rewards across all traces (e.g., OL02/R01, R04, R07, R10).
- **c (Training schedule)**: Required when `cohort_training = true` (e.g., OL02/R02, R09).
- **d (Equipment handover)**: Required when `company_equipment = true` (e.g., OL02/R07, R08, R19), despite exceptions in traces like OL02/R04.
- **f (Remote access)**: Required when `normally_remote = true` (e.g., OL02/R04, R08, R11), though exceptions exist (e.g., OL02/R09).
- **e (Relocation support)**: Required when `support_requested = true` (e.g., OL02/R06, R17, R19), though added in OL02/R04 despite `support_requested = false`.

### Excluded Sections
- **x (Referral award)**: Excluded unless explicitly linked to referral history (e.g., OL02/R04, R11 added without evidence).
- **y (Anniversary benefit)**: Excluded unless explicitly linked to anniversary eligibility (e.g., OL02/R04, R11 added without evidence).

### Unresolved/Untested Sections
- **b (Onboarding contact)**: No clear policy link to any fact (e.g., added in OL02/R04 but not in others).
- **x/y**: Added in some traces without factual linkage (e.g., OL02/R04, R10, R11), but excluded in others (e.g., OL02/R07, R19).

## Conflict Resolution
- **e (Relocation support)**: Conflicting evidence exists (e.g., added in OL02/R04 with `support_requested = false`), but primary rule is `support_requested = true`.
- **d (Equipment handover)**: Conflicting evidence (e.g., not added in OL02/R04 with `company_equipment = true`), but primary rule is `company_equipment = true`.
- **f (Remote access)**: Conflicting evidence (e.g., added in OL02/R09 with `normally_remote = false`), but primary rule is `normally_remote = true`.

## Policy Notes
- Sections may depend on 1-2 facts, but exceptions exist (e.g., `x`, `y` added without evidence in positive traces).
- Universal requirements (e.g., `a`) must be prioritized over conditional exclusions.
