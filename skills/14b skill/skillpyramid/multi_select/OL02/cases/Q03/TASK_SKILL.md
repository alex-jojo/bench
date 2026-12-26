# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections based on explicit factual conditions from the work order

## Possible Strategies
Follow policy-mapped conditions to determine required sections. Always include "a" (Appointment). Include "d" (Equipment handover) if company_equipment = true. Exclude other sections unless their specific conditions are met.

## Retrieved Lessons
- High-level onboarding section selection requires mapping catalog entries to factual conditions rather than assuming based on section names
- "Appointment" (a) is always required for all onboarding
- "Equipment handover" (d) is required when company_equipment = true
- Other sections like "Relocation support" (e) and "Remote access" (f) are excluded when their triggering conditions (support_requested & cross_city_move, normally_remote) are false
- "Referral award" (x) and "Anniversary benefit" (y) are excluded unless explicitly required by policy

## Execution Checklist
1. Add "a" (Appointment) - Always required
2. Check if company_equipment = true (current profile: true)
3. Add "d" (Equipment handover) if company_equipment = true
4. Verify no other sections are required (cohort_training = false, support_requested = false, cross_city_move = false, normally_remote = false)
5. Submit when draft contains exactly the required IDs

## Cautions
- Do not assume section requirements based on name similarity (e.g., "Relocation support" is not required if cross_city_move = false)
- Strictly follow policy-mapped conditions for each catalog entry
- Avoid adding sections for which no factual trigger exists

Current observations and environment feedback always override this skill.