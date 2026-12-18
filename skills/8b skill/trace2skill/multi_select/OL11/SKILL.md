---
name: ol11-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

Use the instance's recorded evidence.

### Mandatory sections
- **c (Training schedule)**: Required if `cohort_training` is true
- **d (Equipment handover)**: Required if `company_equipment` is true
- **f (Remote access)**: Required if `normally_remote` is true

### Prohibited sections
- **x (Referral award)**: Never required
- **y (Anniversary benefit)**: Never required

### Conditional sections
- **e (Relocation support)**: Required if `support_requested` is true OR `cross_city_move` is true
- **b (Onboarding contact)**: Required if `cross_city_move` or `support_requested` is true

**Warning**: Only use the five listed facts (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote) for decisions. Do not add sections not explicitly covered by these facts.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Verify `support_requested` first (adds **e** and **b**)
2. Check `cross_city_move` for relocation-specific sections (add **a** if missing)
3. Confirm `normally_remote` status for remote access (**f**)
4. Always include **a** (Appointment) as the first section
5. Add **c** (Training schedule) if `cohort_training` is true
6. Include **d** (Equipment handover) if `company_equipment` is true
7. Validate dependencies (e.g., `support_requested` for e, `normally_remote` for f) before tool calls
8. Reject any section additions that violate these rules
