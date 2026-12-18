# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select exactly the sections required by policy when the work order is submitted

## Possible Strategies
1. Check if support_requested is true (direct trigger for section e)
2. Verify other flags but only include sections explicitly required by policy

## Retrieved Lessons
- Section **e** (Relocation support) is required when `support_requested = true` regardless of other factors

## Execution Checklist
- Check if `support_requested = true` (current observation shows this is true)
- Add section **e** using `add_section("e")`
- Submit the draft using `submit()`

## Cautions
- Do not add sections based on name similarity alone
- No other sections are required when support_requested is true
- Ensure exactly one instance of section e is added

Current observations and environment feedback always override this skill.