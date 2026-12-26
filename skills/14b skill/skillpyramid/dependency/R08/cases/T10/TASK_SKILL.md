# Worksheet Aggregation Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate store-level totals (`store_totals`) by expanding nested groups, mapping postings to reporting lines, and aggregating by period/store dimensions when starting stock includes base worksheets and account dictionaries.

## Possible Strategies
1. Expand account/period/store groups to unlock source rows
2. Map original postings to reporting lines using attached dictionary
3. Aggregate mapped rows into period/store totals
4. Publish final output when store_totals is available

## Retrieved Lessons
- **dependency-r08-r10**: Expanding account and store groups first unlocks source rows required for mapping. Dictionary attachment must precede mapping operations.
- **data-preparation-workflow**: Aggregation requires mapped_rows output, which must be explicitly generated via map_lines before aggregation.
- **dependency-r08-r17**: Dictionary must be attached before mapping to ensure valid reporting line assignments.

## Execution Checklist
1. Verify account_expanded, period_expanded, and store_expanded are present in available_outputs
   - If missing, apply `expand_account`, `expand_period`, and `expand_store` in any order (each produces required group expansions)
2. Confirm `source_rows` are available (unlocked by group expansions)
3. Apply `map_lines` to assign reporting lines to postings (requires `source_rows` and `dictionary_attached`)
4. Verify `mapped_rows` is present in available_outputs
5. Apply `aggregate` to produce `store_totals` (groups by period, store, and reporting line)
6. Confirm `store_totals` matches required_output in work order
7. Call `publish` to submit worksheet

## Cautions
- Expansions must be applied before mapping (no backward compatibility with supplier-provided outputs)
- Aggregation requires mapped_rows output - do not skip map_lines even if store_totals appears in starting_stock
- Work units are limited (5 available) - prioritize essential operations (expansions, mapping, aggregation)
- Cannot reuse supplier-provided outputs that have already been processed (check available_outputs after each operation)
- Publication must occur only when store_totals is explicitly present in available_outputs

Current observations and environment feedback always override this skill.