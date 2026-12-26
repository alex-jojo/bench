# Map Lines to Source Rows

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign reporting lines to original postings using the `map_lines` tool, leveraging the base worksheet's `source_rows` and existing expanded account/store groups.

## Possible Strategies
1. **Verify Source Rows**: Confirm `source_rows` are present in the base worksheet (via `inspect`).
2. **Expand Groups**: Use `expand_account` and `expand_period` to materialize account and period groupings.
3. **Index Accounts**: Apply `index_accounts` to build the account index.
4. **Map Lines**: Execute `map_lines` to assign reporting lines to original postings.
5. **Publish**: Submit the worksheet when `mapped_rows` is generated.

## Retrieved Lessons
- **workflow-driven-worksheet-preparation**: Sequence of expanding groups, indexing, and mapping ensures required outputs.
- **dependency-r03-r10**: `expand_account`, `index_accounts`, `expand_period`, and `map_lines` suffice to produce `mapped_rows`.
- **dependency-r03-r08**: Expanding store, account, and period groups enables publication when required outputs are present.

## Execution Checklist
1. **Check for `source_rows`**: Use `inspect` to confirm `source_rows` exist in the base worksheet.
2. **Expand Account**: Apply `expand_account` to materialize account groupings.
3. **Index Accounts**: Run `index_accounts` to build the account index.
4. **Expand Period**: Use `expand_period` to enable period-based mapping.
5. **Map Lines**: Execute `map_lines` to assign reporting lines to original postings.
6. **Publish**: Submit the worksheet when `mapped_rows` is generated and all required outputs are present.

## Cautions
- **Verify `source_rows`**: Missing `source_rows` will void the candidate and end the order.
- **Avoid Redundant Steps**: Do not reprocess already completed operations (e.g., `expand_account` already performed).
- **Single-Use Processing**: Once a tool is applied, it cannot be reused. Ensure all prerequisites are met before applying `map_lines`.
- **Environment Feedback**: Current observations override this skill. If `source_rows` are missing, the task cannot proceed.

Current observations and environment feedback always override this skill.