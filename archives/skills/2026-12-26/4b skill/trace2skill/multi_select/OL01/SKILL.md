---
name: ol01-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

Use the instance's recorded evidence.

### Fact-to-section mappings
- `cohort_training` → 'c' (Training schedule) always
- `company_equipment` → 'd' (Equipment handover)
- `cross_city_move` → 'e' (Relocation support) if `support_requested` is true
- `support_requested` → 'e' (Relocation support)
- `normally_remote` → 'f' (Remote access)
- 'b' (Onboarding contact) is a core onboarding step
- 'x' (Referral award) and 'y' (Anniversary benefit) apply only if explicitly required by policy

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Add 'b' (Onboarding contact) as a mandatory first step
2. If `cohort_training` is true, add 'c' (Training schedule)
3. If `company_equipment` is true, add 'd' (Equipment handover)
4. If `support_requested` is true, add 'e' (Relocation support) only if `cross_city_move` is true
5. If `normally_remote` is true, add 'f' (Remote access)
6. Avoid adding 'x' and 'y' unless explicitly required by the facts
7. Use reward signals to validate section relevance and prioritize early rewards
8. Check draft before adding to avoid duplicates and ensure alignment with policy
