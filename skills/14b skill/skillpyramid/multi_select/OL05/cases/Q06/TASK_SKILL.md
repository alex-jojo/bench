# Onboarding Section Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selection-based workflow to determine required onboarding sections based on employee facts and company policy

## Possible Strategies
Use employee facts to evaluate each catalog entry against policy rules that may link attributes to specific IDs. Focus on explicit fact-to-section mappings rather than intuitive assumptions.

## Retrieved Lessons
- From multi-select-ol05-r20: Remote access (f) is required when normally_remote=true
- From multi-select-ol05-r01: Training schedule (c) is required when cohort_training=true
- From multi-select-ol05-r03: Equipment handover (d) is required when company_equipment=true
- From multi-select-ol05-r04: Relocation support (e) is required when support_requested=true
- From multi-select-ol05-r15: Some sections (a, b, c, d, x, y) may be universally required, but this requires explicit policy confirmation

## Execution Checklist
1. Evaluate each catalog entry against the five facts in work_order.flags
2. Add section IDs based on explicit policy rules (e.g., f when normally_remote=true)
3. Avoid adding sections not explicitly justified by the facts
4. Ensure no duplicates or missing required IDs in final submission

## Cautions
- Do not assume section requirements based on name matches
- Strictly follow policy rules and fact evaluations
- Avoid adding sections like x/y unless directly tied to the request
- Ensure final submission contains exact set of required IDs

Current observations and environment feedback always override this skill.