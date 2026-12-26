# Source Row Expansion Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Extract source rows with period, store, source account, and signed amount from a structured worksheet by expanding required groups

## Possible Strategies
1. Expand account, period, and store groups sequentially to unlock source data (per dependency-r05-r08)
2. Verify source_rows meets target format requirements after expansion
3. Validate all required fields (period, store, account, signed amount) are present

## Retrieved Lessons
- **dependency-r05-r08**: Expanding account, period, and store groups in sequence generates source_rows directly, allowing immediate publication without additional processing
- **group-expansion-key-materialization**: When deliverable requires group-expanded state, expanding relevant groups directly produces required outputs
- **dependency-r05-r20**: Store group expansion is a prerequisite for source_rows generation, though additional steps may be needed for full deliverable completion

## Execution Checklist
1. [Inspect] Confirm starting_stock contains base_worksheet and no prior expansions
2. [Expand] Apply `expand_account` to unlock account group data
3. [Expand] Apply `expand_period` to unlock period group data
4. [Expand] Apply `expand_store` to unlock store group data
5. [Verify] Check if `source_rows` appears in available_outputs
6. [Publish] Submit worksheet when source_rows meets deliverable requirements

## Cautions
- Expansions must follow outermost-group-first rule (dependency-r05-r11)
- Work units are limited (3 available) - expansions consume 1 unit each
- Expansion operations are single-use and irreversible
- Publication requires all required fields (period, store, account, signed amount) to be present in source_rows

Current observations and environment feedback always override this skill.