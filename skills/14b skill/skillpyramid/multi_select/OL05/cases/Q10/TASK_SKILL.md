# Onboarding Section Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Multi-select decision-making for onboarding work orders based on five boolean facts and company policy.

## Possible Strategies
1. Parse the work order's five boolean facts (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote)
2. Cross-reference each catalog entry with the facts using policy rules
3. Add required sections one at a time based on fact-based dependencies

## Retrieved Lessons
- From multi-select-ol05-r20: Focus on fact-based selection rather than assumption
- From multi-select-ol05-r04: Check each catalog entry independently against facts
- From multi-select-ol05-r17: Consider cross-fact dependencies for section requirements

## Execution Checklist
1. **Check cohort_training (true)**:
   - Add "a" (Appointment) if required by policy (observed in r20 as rewarded when cohort training is true)
   - Add "c" (Training schedule) if required by policy (observed in r04 as required when cohort_training is true)

2. **Check cross_city_move (true)**:
   - Add "b" (Onboarding contact) if required by policy (observed in r17 as required when cross_city_move is true)

3. **Check support_requested (true)**:
   - Add "e" (Relocation support) if required by policy (observed in r04 and r17 as required when support_requested is true)

4. **Check company_equipment (false)**:
   - Skip "d" (Equipment handover) as it's only required when company_equipment is true

5. **Check normally_remote (false)**:
   - Skip "f" (Remote access) as it's only required when normally_remote is true

6. **Exclude unrelated sections**:
   - Skip "x" (Referral award) and "y" (Anniversary benefit) as they have no factual linkage

## Cautions
- Do not assume sections are required based on name similarity; strictly follow policy rules
- Verify each catalog entry against all five facts
- Avoid adding sections not explicitly required by the policy
- Ensure no duplicates or omissions in the final draft

Current observations and environment feedback always override this skill.