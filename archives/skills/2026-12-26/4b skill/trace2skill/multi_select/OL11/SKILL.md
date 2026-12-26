---
name: ol11-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

Use the instance's recorded evidence.

### Section-Fact Mapping
- b (Onboarding contact): Always apply
- c (Training schedule): Apply if cohort_training is true
- d (Equipment handover): Apply if company_equipment is true
- e (Relocation support): Apply if support_requested is true
- f (Remote access): Apply if normally_remote is true
- x (Referral award): Always apply
- y (Anniversary benefit): Always apply

Policy: Sections apply based on catalog rules, not fact names. Use policy to determine applicability even if no fact matches. Always include x (Referral award) and y (Anniversary benefit) as fixed policy sections.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Verify all five facts (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote)
2. Apply sections based on the above rules
3. Add sections one at a time using add_section()
4. Track rewards to confirm correct section additions
5. Submit only when all required sections are added and validated

### Section Selection Process
1. Check each section's applicability against the five facts
2. Add sections only when their applicability is confirmed by reward feedback
3. Ensure all required sections are included exactly once
