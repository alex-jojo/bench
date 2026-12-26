# Store Close Aggregation Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Financial-worksheet-aggregation: Deliver one signed total per period, store, and reporting line via worksheet processing

## Possible Strategies
1. Load account dictionary and index accounts to enable reporting line mapping
2. Expand period and store groups to unlock source rows
3. Map postings to reporting lines using indexed accounts
4. Aggregate mapped rows into store-level totals
5. Publish final output when store_totals is complete

## Retrieved Lessons
- From **dependency-r11-r20**: Expanding store and period groups is required to unlock source_rows, which are prerequisites for mapping operations
- From **dependency-r11-r05**: Period expansion must precede line mapping to ensure source_rows are available
- From **dependency-r11-r07**: Indexing accounts must precede mapping lines to enable reporting line assignment

## Execution Checklist
1. Verify if dictionary_attached is missing - if so, perform `load_dictionary` first
2. Check if account_index is missing - if so, perform `index_accounts` before mapping
3. Ensure period_expanded is available - perform `expand_period` if missing
4. Confirm source_rows are available (unlocked by period expansion)
5. Execute `map_lines` to assign reporting lines to postings
6. Perform `aggregate` to produce store_totals by period/store/reporting-line
7. Use `publish` when store_totals matches deliverable requirements

## Cautions
- Single-use operations: Reusing any tool (e.g., expand_period) after it's been performed voids the worksheet
- Resource constraints: Only 7 work units and 9 calls available - avoid redundant steps
- Aggregation requires mapped_rows as prerequisite; do not call `aggregate` before `map_lines`
- Period expansion must precede line mapping to ensure source_rows are available
- Publication fails if store_totals does not exactly match "one signed total per period, store, and reporting line" requirement

Current observations and environment feedback always override this skill.