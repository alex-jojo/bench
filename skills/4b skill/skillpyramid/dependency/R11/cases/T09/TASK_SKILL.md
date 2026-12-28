# Source Posting Configuration

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Process the worksheet to deliver original postings with period, store, source account, and signed amount details by expanding account, store, and period groups, mapping lines, and publishing when the worksheet meets the required output.

## Possible Strategies
1. Expand store, period, and account groups to expose data.
2. Index accounts to link source accounts to supplier records.
3. Map lines to assign reporting lines to original postings.
4. Publish when the worksheet contains `source_rows` with the required details.

## Retrieved Lessons
- **use-specific-tool-for-required-output**: Apply the correct tool (e.g., `map_lines`) to generate the required output (`source_rows`).
- **dependency-r11-r08**: Expand account, store, and period groups in sequence to enable `source_rows` availability after period expansion.
- **dependency-r11-r17**: Use `map_lines` after `index_accounts` to assign reporting lines, as `map_lines` directly produces `mapped_rows` (critical for deliverable).

## Execution Checklist
1. **Expand store group** (`expand_store`) to get `store_expanded`.
2. **Expand period group** (`expand_period`) to get `period_expanded`.
3. **Expand account group** (`expand_account`) to get `account_expanded`.
4. **Index accounts** (`index_accounts`) to get `account_index`.
5. **Map lines** (`map_lines`) to get `mapped_rows`.
6. **Inspect** (`inspect`) to verify `source_rows` are available in `available_outputs`.
7. **Publish** (`publish`) when `source_rows` meet the deliverable criteria.

## Cautions
- Ensure all prerequisite expansions (store, period, account) are completed before mapping lines.
- Avoid reapplying tools already performed (e.g., `expand_store` after it’s been used).
- If `source_rows` are missing after mapping, recheck the order of expansions and ensure `map_lines` is applied correctly.
- Use `inspect` to confirm `source_rows` are present before publishing.

Current observations and environment feedback always override this skill.