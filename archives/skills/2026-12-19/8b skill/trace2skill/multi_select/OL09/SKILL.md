---
name: ol09-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

Use the instance's recorded evidence.

### Fact-Section Mapping
| Fact | Required Section(s) |
|------|---------------------|
| company_equipment = true | d |
| support_requested = true | e, x |
| cross_city_move = true | a, b, x |
| normally_remote = true | d, f |
| cohort_training = true | c |

### Explicit Rules
- **a (Appointment)**: Always required for new hires.
- **b (Onboarding contact)**: Always required.
- **x (Referral award)**: Required if `support_requested=true` or `cross_city_move=true`.
- **e (Relocation support)**: Required if `support_requested=true`.
- **d (Equipment handover)**: Required if `normally_remote=true` (regardless of `company_equipment`).
- **f (Remote access)**: Required if `normally_remote=true` and `company_equipment=false`.
- **y (Anniversary benefit)**: Required if a start date is explicitly mentioned in the request.
- **x/y**: Never add unless explicitly stated in the request.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. **Prioritize fixed sections**: Always add 'a' (Appointment) and 'b' (Onboarding contact) first.
2. **Evaluate in this order**: `cross_city_move` → `support_requested` → `normally_remote` → `company_equipment`.
3. **Add sections based on rules**:
   - If `support_requested=true`, add 'e' (Relocation support) and 'x' (Referral award).
   - If `cross_city_move=true`, add 'a', 'b', and 'x' (if not already added).
   - If `normally_remote=true`, add 'd' (Equipment handover) and 'f' (Remote access) if `company_equipment=false`.
   - If `cohort_training=true`, add 'c' (Training schedule).
   - If a start date is explicitly mentioned, add 'y' (Anniversary benefit).
4. **Validate**: Confirm each addition aligns with policy and fact dependencies. Ensure no duplicates and all required IDs are included exactly once.
