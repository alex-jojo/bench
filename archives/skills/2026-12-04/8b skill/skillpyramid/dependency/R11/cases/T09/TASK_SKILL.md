# Source Posting Register

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver source postings with period, store, source account, and signed amount by expanding account, store, and period groups, then publishing the worksheet.

## Possible Strategies
Expand account, store, and period groups to unlock source_rows metadata, then publish the worksheet. This approach avoids redundant operations and ensures required outputs are available.

## Retrieved Lessons
- **expand-group-output**: Use expand_account, expand_store, and expand_period to generate required group outputs.
- **dependency-r11-r08**: Sequential expansion of all three groups unlocks source_rows for publication.
- **dependency-r11-r14**: Check for existing outputs in available_outputs/starting_stock to avoid redundant tool calls.

## Execution Checklist
1. **Check Available Outputs**: Use `inspect` to confirm `account_expanded`, `store_expanded`, and `period_expanded` are not already in `available_outputs` or `starting_stock`.
2. **Expand Account Group**: Apply `expand_account` to generate `account_expanded` if missing.
3. **Expand Store Group**: Apply `expand_store` to generate `store_expanded` if missing.
4. **Expand Period Group**: Apply `expand_period` to generate `period_expanded` if missing.
5. **Verify Outputs**: Confirm `account_expanded`, `store_expanded`, and `period_expanded` are in `available_outputs`.
6. **Publish Worksheet**: Execute `publish` to submit the worksheet with `source_rows` as the deliverable.

## Cautions
- Do not expand groups if their outputs are already present in `available_outputs` or `starting_stock`.
- Ensure sufficient work units (minimum 3) remain before final publication.
- Avoid applying tools like `load_dictionary` if `dictionary_attached` is already available.
- Publication succeeds only if all required outputs are present and no prerequisites are missing.

Current observations and environment feedback always override this skill.