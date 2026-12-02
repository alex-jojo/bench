# Source Row Delivery Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver source_rows with period, store, source account, and signed amount details by expanding groups and verifying deliverable completeness

## Possible Strategies
1. Expand account/period/store groups to unlock source_rows
2. Verify source_rows meets deliverable requirements
3. Publish when all prerequisites are satisfied

## Retrieved Lessons
- From dependency-r02-r08: Expanding period → store → account groups enables source_rows without mapping (confirmed in trajectory R08)
- From dependency-r02-r20: Avoid mapping operations when deliverable explicitly requires source_rows
- From dependency-r02-r18: Account expansion is critical for deliverables requiring account details

## Execution Checklist
1. Expand period group using `expand_period` (if not already available)
2. Expand store group using `expand_store` (if not already available)
3. Expand account group using `expand_account` (if not already available)
4. Verify source_rows appears in available_outputs
5. Apply `publish` when source_rows meets deliverable requirements

## Cautions
- Avoid redundant expansions that consume work units
- Ensure source_rows contains all required fields (period, store, account, amount)
- Verify deliverable requirements before applying mapping operations
- Publication should only occur when all required outputs are present

Current observations and environment feedback always override this skill.