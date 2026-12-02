# Source Posting Register Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate source_rows with period, store, source account, and signed amount for worksheet publication

## Possible Strategies
1. Expand account group to expose source_rows (based on dependency-r02-r08)
2. Verify source_rows availability after expansion
3. Publish worksheet when deliverable requirements are met

## Retrieved Lessons
- From dependency-r02-r08: Expanding account groups enables source_rows when period_expanded is already available
- From dependency-r02-r20: Avoid mapping operations when deliverable explicitly requires source_rows
- From dependency-r02-r05: Expand account group first to generate account index if mapping is required

## Execution Checklist
1. Confirm period_expanded is available (already in starting_stock)
2. Apply `expand_account` to generate account_expanded (costs 1 work unit)
3. Verify source_rows appears in available_outputs after expansion
4. Apply `publish` to submit worksheet (costs 0 work units)

## Cautions
- Avoid redundant expansions of period or store groups when source_rows are the deliverable
- Verify work units before expanding nested groups (only 2 available)
- Do not apply map_lines or index_accounts when source_rows are explicitly required
- If source_rows remains missing after account expansion, consider expanding store group as fallback

Current observations and environment feedback always override this skill.