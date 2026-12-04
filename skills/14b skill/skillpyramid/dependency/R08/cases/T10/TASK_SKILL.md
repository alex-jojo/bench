# Ledger Close Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Data-aggregation task to produce store_totals grouped by period, store, and reporting line, using minimal calls and respecting single-use processing constraints.

## Possible Strategies
1. Validate dictionary_attachment prerequisite (already satisfied via starting_stock)
2. Expand account/period/store groups sequentially to unlock source_rows
3. Map source rows to reporting lines using dictionary_attached
4. Aggregate mapped data into store_totals
5. Publish final output when store_totals is available

## Retrieved Lessons
- Ensure dictionary_attached is present before unlocking source_rows/mapped_rows (from group-expansion-and-prerequisite-validation)
- Expand period/account/store groups sequentially to unlock source data (from dependency-r08-r08)
- Map lines only after dictionary load and store expansion (from dependency-r08-r05)
- Avoid redundant operations already performed by supplier (from common_instructions)

## Execution Checklist
1. **Verify** dictionary_attached is present in starting_stock (already satisfied)
2. **Expand** period group (if not already expanded)
3. **Expand** account group (if not already expanded)
4. **Expand** store group (if not already expanded)
5. **Confirm** source_rows is available in available_outputs after expansions
6. **Execute** map_lines to produce mapped_rows
7. **Execute** aggregate to produce store_totals
8. **Publish** when store_totals is available and work_units > 0

## Cautions
- Cannot reuse operations already performed by supplier (check available_outputs first)
- Aggregation requires mapped_rows as prerequisite (validate before calling aggregate)
- Processing operations consume work units and calls (track remaining_calls and work_units)
- Must avoid redundant expansions of already-opened groups (check available_outputs for existing expansions)
- Publication must occur only after store_totals is fully materialized

Current observations and environment feedback always override this skill.