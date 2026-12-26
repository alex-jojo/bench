# Worksheet Mapping for Reporting Lines

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Hierarchical mapping of original postings to reporting lines using pre-indexed account data while preserving year-end adjustment entries.

## Possible Strategies
Leverage existing account index and dictionary attachments to map source postings. Expand store groups to expose source_rows if not already available, then apply mapping operation.

## Retrieved Lessons
- Structured hierarchical data processing workflows confirm that mapping requires source_rows and account_index as prerequisites
- Dependency R06-R05 establishes that expand_store is necessary to expose source_rows when they're not in starting_stock
- Dependency R06-R10 confirms the sequence: expand_period/store → index_accounts → map_lines for reporting-line detail

## Execution Checklist
1. Confirm availability of source_rows:
   - If missing, execute `expand_store` to unlock source_rows (costs 1 work unit)
2. Verify account_index is available (already in starting_stock)
3. Execute `map_lines` to assign reporting lines to postings (costs 1 work unit)
4. Confirm mapped_rows output is present in available_outputs
5. Execute `publish` to submit deliverable (costs 0 work units)

## Cautions
- Avoid redundant expansions of account/period groups when outputs are already in starting_stock
- Ensure at least 2 work units remain before executing mapping operations
- Verify year-end adjustment entries remain intact in source_rows before mapping
- Do not apply aggregation operations unless store_totals is explicitly requested

Current observations and environment feedback always override this skill.