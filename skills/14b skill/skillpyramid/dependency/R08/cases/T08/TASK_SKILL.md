# Year-End Adjustment Aggregation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate store_totals with one signed total per period, store, and reporting line while preserving year-end adjustment entries. Requires mapping source rows to reporting lines and aggregating with grouping keys.

## Possible Strategies
1. Validate dictionary attachment prerequisite before mapping
2. Map source rows to reporting lines using dictionary-attached data
3. Aggregate mapped rows with grouping keys for final totals
4. Publish when store_totals is available

## Retrieved Lessons
- Ensure dictionary_attached exists before mapping operations (group-expansion-and-prerequisite-validation)
- Verify period/account/store expansions are already in starting_stock (dependency-r08-r08)
- Map reporting lines after dictionary attachment (dependency-r08-r17)
- Confirm source_rows availability from starting_stock (dependency-r08-r05)

## Execution Checklist
1. **Inspect** worksheet to confirm missing dictionary_attached
2. **Load dictionary** via `load_dictionary` to produce dictionary_attached
3. **Apply map_lines** to source_rows (requires dictionary_attached) to generate mapped_rows
4. **Aggregate** mapped_rows with grouping keys (period, store, reporting line) to produce store_totals
5. **Publish** when store_totals is available in available_outputs

## Cautions
- Work unit budget limits to 4 steps; avoid redundant operations
- Preserve adjustment entries during aggregation by avoiding premature aggregation
- Do not reuse supplier-provided operations that would void the candidate
- Dictionary attachment must precede all mapping operations

Current observations and environment feedback always override this skill.