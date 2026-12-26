# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional multi-select of onboarding sections based on five factual attributes (normally_remote, support_requested, etc.) and company policy.

## Possible Strategies
1. Always include "a" (Appointment) for all onboarding
2. Include "f" (Remote access) if normally_remote = true
3. Include "e" (Relocation support) only if support_requested = true AND cross_city_move = true
4. Include "d" (Equipment handover) if company_equipment = true
5. Include "c" (Training schedule) if cohort_training = true
6. Exclude "x" (Referral award) and "y" (Anniversary benefit) unless explicitly required by policy

## Retrieved Lessons
- From fact-driven-section-selection-policy: Section names do not guarantee inclusion; policy rules must be explicitly verified
- From multi-select-ol02-r03: Remote access (f) is required when normally_remote = true, even if not explicitly mentioned in the request
- From multi-select-ol02-r06: Relocation support (e) is excluded when cross_city_move = false despite support_requested = true
- From multi-select-ol02-r08: Equipment handover (d) is required when company_equipment = true, but not in this case
- From multi-select-ol02-r10: Appointment (a) is always required, even when other sections might seem more relevant

## Execution Checklist
1. Verify "a" (Appointment) is always included
2. Check normally_remote status:
   - If true, include "f" (Remote access)
3. Check support_requested and cross_city_move:
   - Only include "e" (Relocation support) if both are true
4. Check company_equipment:
   - Include "d" (Equipment handover) if true
5. Check cohort_training:
   - Include "c" (Training schedule) if true
6. Exclude "x" and "y" unless explicitly required by policy
7. Submit only when draft contains exactly the required IDs

## Cautions
- Do not assume section requirements based on name similarity (e.g., "Relocation support" does not automatically require section e)
- Verify each catalog entry independently against facts
- Policy may exclude sections that seem intuitively relevant
- Avoid adding sections based on assumptions about their names
- Current observations and environment feedback always override this skill

Current observations and environment feedback always override this skill.