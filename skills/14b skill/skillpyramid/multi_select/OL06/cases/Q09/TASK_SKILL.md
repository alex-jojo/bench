# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections based on employee facts (cross_city_move, support_requested, etc.) while enforcing universal policy requirements.

## Possible Strategies
1. Enforce universal appointment requirement (section "a") unconditionally
2. Add relocation support (section "e") when both cross_city_move and support_requested are true
3. Verify no sections are added based solely on name matches (e.g., "d" is not required when company_equipment is false)
4. Exclude sections not explicitly required by facts or policy (e.g., "x", "y", "f")

## Retrieved Lessons
- Relocation support (e) is required when support_requested is true and cross_city_move is true (from multi-select-ol06-r01)
- Appointment (a) is universally required for all onboarding tasks (from universal-appointment-requirement referenced in multiple skills)
- Equipment handover (d) is only required when company_equipment is true (contrary to some conflicting observations in retrieved skills)

## Execution Checklist
1. [reuse skill: universal-appointment-requirement] - Add section "a" (Appointment) first
2. Check if cross_city_move is true AND support_requested is true → Add section "e" (Relocation support)
3. Verify company_equipment is true → Add section "d" (Equipment handover) if applicable
4. Do not add sections "f", "x", or "y" as they are not fact-linked in this case
5. Submit when draft contains exactly ["a", "e"]

## Cautions
- Do not assume sections are required based on name matches alone (e.g., "d" is not needed when company_equipment is false)
- Verify universal requirements like appointment (a) are always included first
- Avoid adding sections not explicitly required by facts or policy (e.g., "x", "y")
- Task fails if extra sections are included or if required sections are missing

Current observations and environment feedback always override this skill.