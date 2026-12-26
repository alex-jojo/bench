# Onboarding Section Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections (ID a-y) based on five defined employee facts and company policy rules.

## Possible Strategies
1. Always include section "a" (Appointment) via universal policy
2. Evaluate other sections against the five facts using evidence-based rules
3. Add sections sequentially using add_section() and submit when complete

## Retrieved Lessons
- Universal appointment requirement: Section "a" must be included for all onboarding tasks regardless of other conditions (from multi-select-ol06-r05)
- Fact-based evaluation: Sections should only be added if their inclusion is explicitly supported by the five defined facts (from multi-select-ol06-r01)
- Avoid assumptions: Do not assume section requirements based on name similarity (from multi-select-ol06-r08)

## Execution Checklist
1. Add section "a" (Appointment) first - this is universally required
2. Check each of the five facts:
   - cohort_training (false) → exclude section "c" (Training schedule)
   - company_equipment (false) → exclude section "d" (Equipment handover)
   - cross_city_move (false) → exclude section "e" (Relocation support)
   - support_requested (false) → exclude section "e" (Relocation support)
   - normally_remote (false) → exclude section "f" (Remote access)
3. Sections "b", "x", and "y" have no direct factual linkage in this case and should be excluded
4. Submit the draft containing only section "a"

## Cautions
- Never assume a section is required just because its name matches a fact
- Strictly follow policy rules even if they contradict intuitive expectations
- Verify each section against all five facts before adding
- Do not include sections that depend on false facts

Current observations and environment feedback always override this skill.