---
name: ol12-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

Use the instance's recorded evidence.

### Fact-to-section mappings
- If cohort_training is true, add section "c" (Training schedule)
- If company_equipment is true, add section "d" (Equipment handover)
- If cross_city_move is true or support_requested is true, add section "e" (Relocation support)
- If normally_remote is true, add section "f" (Remote access)

Only sections directly tied to the five facts (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote) apply. Add exactly one section per fact.

Policy overrides fact-based interpretations when sections are explicitly required by the policy.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Verify the five facts from the work order
2. Apply the above rules to select sections
3. Use add_section for each required ID
4. Exclude 'a' (Appointment), 'x' (Referral award), and 'y' (Anniversary benefit) unless explicitly tied to the facts
5. Submit only when all required sections are included exactly once

Incremental steps: Check policy criteria, add sections, validate with rewards, repeat until submission.
