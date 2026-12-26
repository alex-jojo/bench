# Complete skill directory

## File SKILL.md

---
name: ol01-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

Use the instance's recorded evidence.


### Section-specific applicability
- **a (Appointment)**: Required if *cohort_training* = true or *cross_city_move* = true
- **b (Onboarding contact)**: Always required
- **c (Training schedule)**: Always required
- **d (Equipment handover)**: Required if *company_equipment* = true
- **e (Relocation support)**: Required if *support_requested* = true
- **f (Remote access)**: Required if *normally_remote* = true
- **x (Referral award)**: Never required unless explicitly stated in the request
- **y (Anniversary benefit)**: Never required unless explicitly stated in the request
- All sections must be checked independently against the five facts before addition

## Procedure

Read the current task, apply the policy, and use the available tools to finish.


### Verification steps
1. For each catalog entry, cross-check against the five facts in the work order
2. Use the applicability table in [references/applicability-evidence.md](references/applicability-evidence.md) for decision-making
3. Reject sections with no policy-triggering fact (e.g., x/y here)
4. Add sections only when conditions are explicitly met
5. Validate conflicting conditions (e.g., e requires *support_requested*, not *cross_city_move*)
6. Add sections in order of policy dependency (e.g., d before e if both applicable)


## File references/applicability-evidence.md

# Applicability Evidence

## Section Conditions
- **a**: cohort_training = true OR cross_city_move = true
- **b**: Always required
- **c**: Always required
- **d**: company_equipment = true
- **e**: support_requested = true
- **f**: normally_remote = true
- **x/y**: Explicit mention in initial.request only

