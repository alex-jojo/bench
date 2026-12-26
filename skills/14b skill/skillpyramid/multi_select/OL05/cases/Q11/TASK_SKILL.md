# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Multi-select decision-making for onboarding work orders based on employee facts and company policy.

## Possible Strategies
1. Parse employee facts from work_order.flags
2. Evaluate each catalog entry against the facts using policy rules
3. Add required section IDs incrementally
4. Submit when all required sections are included

## Retrieved Lessons
- From multi-select-ol05-r20: Relocation support (e) is excluded when support_requested is false, even with cross_city_move true
- From multi-select-ol05-r04: Equipment handover (d) is required when company_equipment is true
- From multi-select-ol05-r17: Equipment handover (d) is tied to company_equipment, and remote access (f) is tied to normally_remote

## Execution Checklist
1. Check company_equipment: If true, add "d" (Equipment handover)
2. Check normally_remote: If true, add "f" (Remote access)
3. Check support_requested: If false, exclude "e" (Relocation support) despite cross_city_move
4. Do not assume sections based on name matches (e.g., "a" or "b" without explicit policy linkage)
5. Exclude unrelated sections like "x" (Referral award) and "y" (Anniversary benefit) without fact-based justification

## Cautions
- Do not assume section requirements based solely on name matches
- Must follow company policy even if it contradicts intuitive expectations
- Must check each catalog entry independently against facts
- Avoid adding sections without explicit policy linkage to the current facts

Current observations and environment feedback always override this skill.