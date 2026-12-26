---
name: ol08-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

Use the instance's recorded evidence.

### Fact-to-section mapping
- **cohort_training** → c (Training schedule)
- **company_equipment** → d (Equipment handover)
- **cross_city_move** → b (Onboarding contact)
- **support_requested** → e (Relocation support)
- **normally_remote** → f (Remote access)

**Policy exceptions**: Sections x (Referral award) and y (Anniversary benefit) are never added without explicit evidence of eligibility. Always include sections not explicitly excluded by facts, even if not directly tied to the request.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Verify cross_city_move: add 'b' if true
2. Verify company_equipment: add 'd' if true
3. Verify support_requested: add 'e' if true
4. Verify normally_remote: add 'f' if true
5. Verify cohort_training: add 'c' if true
6. Always add 'b' for cross_city_move
7. Reject sections a, x, y unless explicitly required by the facts
8. Confirm all required sections are present before submitting
