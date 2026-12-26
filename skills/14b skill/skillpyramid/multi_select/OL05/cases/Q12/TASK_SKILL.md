# Onboarding Section Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Multi-select decision-making for onboarding work orders based on employee facts and policy dependencies.

## Possible Strategies
1. Map each catalog entry to employee facts using company policy
2. Evaluate each section independently against policy rules
3. Add only sections explicitly required by one or two facts
4. Submit final selection when all required IDs are included

## Retrieved Lessons
- Policy requires fact-based evaluation of each catalog entry (multi-select-ol05-r20)
- Section selection depends on specific fact combinations (multi-select-ol05-r04)
- Cross-city move and support requested trigger relocation support (multi-select-ol05-r17)

## Execution Checklist
1. Parse employee facts:
   - cohort_training: true
   - company_equipment: true
   - cross_city_move: true
   - support_requested: true
   - normally_remote: true

2. Evaluate each catalog entry:
   - **b (Onboarding contact)**: Required when cross_city_move=true (per r17)
   - **c (Training schedule)**: Required when cohort_training=true (per r04)
   - **d (Equipment handover)**: Required when company_equipment=true (per r04/r17)
   - **e (Relocation support)**: Required when support_requested=true (per r04/r17)
   - **f (Remote access)**: Required when normally_remote=true (per r04/r02)

3. Add required section IDs sequentially:
   - add_section("b")
   - add_section("c")
   - add_section("d")
   - add_section("e")
   - add_section("f")

4. Submit final selection when all required IDs are included

## Cautions
- Do not assume sections are required based on name matching alone; strictly follow policy dependencies
- Verify each catalog entry independently against facts
- Avoid adding sections (like x/y) without direct factual linkage
- Check for policy specifics if uncertain about sections like c or e

Current observations and environment feedback always override this skill.