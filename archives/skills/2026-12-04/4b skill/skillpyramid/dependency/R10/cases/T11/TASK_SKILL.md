# Map and Publish Source Rows

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Process the worksheet to deliver one original posting per row with its period, store, source account, and signed amount.

## Possible Strategies
1. Expand period and account groups to ensure contextual grouping.
2. Use `map_lines` to assign reporting lines to original postings.
3. Verify `mapped_rows` contains required fields.
4. Publish when the worksheet meets the target deliverable.

## Retrieved Lessons
- **sequential-group-expansion-mapping**: Expand store, period, and account groups first to materialize grouping keys.
- **dependency-r10-r05**: Use `map_lines` after indexing and expanding accounts to generate `mapped_rows`.
- **dependency-r10-r07**: Validate `store_totals` via indexing, mapping, and aggregation, but this task requires `source_rows`.

## Execution Checklist
1. **Check available outputs**: Confirm `store_expanded` is present (from starting stock).
2. **Expand period**: Use `expand_period` to materialize period grouping.
3. **Expand account**: Use `expand_account` to materialize account grouping.
4. **Index accounts**: Use `index_accounts` to link source accounts to supplier records.
5. **Map lines**: Apply `map_lines` to assign reporting lines, generating `mapped_rows`.
6. **Verify fields**: Ensure `mapped_rows` contains period, store, source account, and signed amount.
7. **Publish**: Submit worksheet via `publish` when criteria are met.

## Cautions
- Avoid reapplying operations already performed by the supplier (e.g., `store_expanded` is preloaded).
- Ensure no missing prerequisites when using `map_lines` (e.g., `account_index` must be available).
- Use the fewest calls to meet the target deliverable.
- If `map_lines` fails, recheck grouping expansions and indexing steps.
- Publication is only valid when all required outputs (e.g., `mapped_rows`) are explicitly present.

Current observations and environment feedback always override this skill.