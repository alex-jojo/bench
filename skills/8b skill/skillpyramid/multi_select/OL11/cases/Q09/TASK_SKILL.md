# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects required section IDs for onboarding workflows based on employee attributes and policy rules.

## Possible Strategies
1. Check if `support_requested = true` (employee has requested relocation support)
2. If true, require section **e** (Relocation support)
3. Verify no other sections are required based on current facts

## Retrieved Lessons
- Section **e** (Relocation support) is required when `support_requested = true` regardless of other factors like `cross_city_move` or `company_equipment`

## Execution Checklist
- Check `support_requested` flag value
- If true, add_section("e")
- Submit when all required sections are added

## Cautions
- Do not add sections not explicitly required by policy
- Verify dependencies between facts and catalog entries
- Avoid adding duplicates or unneeded sections

Current observations and environment feedback always override this skill.