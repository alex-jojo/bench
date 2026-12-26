# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select onboarding sections based on employee facts while ensuring universal appointment requirement is enforced

## Possible Strategies
1. Enforce universal appointment requirement for all onboarding tasks
2. Add relocation support section when cross_city_move is true
3. Add equipment handover section unconditionally
4. Avoid sections not explicitly required by facts or policy

## Retrieved Lessons
- Universal appointment requirement (section "a") is mandatory for all onboarding tasks (from multi-select-ol06-r01, r05, r06, r10)
- Relocation support (section "e") is required when cross_city_move is true (from multi-select-ol06-r10, r12)
- Equipment handover (section "d") is required regardless of company_equipment status (from multi-select-ol06-r12)

## Execution Checklist
1. Add section "a" (Appointment) as mandatory requirement
2. Add section "e" (Relocation support) when cross_city_move is true
3. Add section "d" (Equipment handover) unconditionally
4. Do not add sections "b", "c", "f", "x", or "y" as they are not required by current facts
5. Verify draft contains exactly the required sections: "a", "d", and "e"

## Cautions
- Do not assume section requirements based solely on name matches
- Verify policy dependencies for each section
- Avoid adding untested sections like "x" (Referral award) or "y" (Anniversary benefit)
- Ensure universal appointment requirement is always applied first

Current observations and environment feedback always override this skill.