# Ledger Close: Period-Store Aggregation with Adjustment Preservation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate period-store reporting totals (`store_totals`) while preserving year-end adjustment entries, including their signed amounts and separate entries.

## Possible Strategies
1. **Expand Groups**: Use `expand_store`, `expand_account`, and `expand_period` to materialize key groupings.
2. **Index Data**: Apply `index_accounts` to link source accounts to supplier records.
3. **Map Lines**: Use `map_lines` after dictionary attachment to assign reporting lines.
4. **Aggregate Totals**: Apply `aggregate` to produce `store_totals` by period and store.
5. **Publish**: Submit the worksheet when all required outputs (`store_totals`, `period_expanded`, `store_expanded`, `account_expanded`) are present.

## Retrieved Lessons
- **Sequential Tool Application**: Follow the order: expand_store → expand_account → expand_period → index_accounts → map_lines → aggregate (workflow-driven-worksheet-preparation).
- **Preservation of Adjustments**: Avoid reapplying operations that would merge adjustment entries (dependency-r03-r10).
- **Aggregate as Primary Tool**: Use `aggregate` for `store_totals` rather than `map_lines` (dependency-r03-r15).

## Execution Checklist
1. **Inspect Initial State**: Use `inspect` to confirm available outputs (`base_worksheet`, `account_expanded`, `period_expanded`, `store_expanded`, `source_rows`) and missing prerequisites (`account_index`, `dictionary_attached`, `mapped_rows`).
2. **Expand Groups**:
   - Call `expand_store` to materialize store groupings.
   - Call `expand_account` to materialize account groupings.
   - Call `expand_period` to materialize period groupings.
3. **Index Accounts**:
   - Call `index_accounts` to build the account index (`account_index`).
4. **Load Dictionary** (if missing):
   - Call `load_dictionary` to attach the account dictionary (`dictionary_attached`), ensuring `map_lines` can map source rows to reporting lines.
5. **Map Lines**:
   - Call `map_lines` to assign reporting lines to source rows, using the attached dictionary.
6. **Aggregate Totals**:
   - Call `aggregate` to generate `store_totals` by period and store, preserving adjustment entries.
7. **Publish**:
   - Call `publish` when `store_totals`, `period_expanded`, `store_expanded`, and `account_expanded` are present, and adjustment entries are unmodified.

## Cautions
- **Prerequisite Checks**: Do not reapply tools already performed (e.g., `expand_store` is irreversible).
- **Adjustment Preservation**: Ensure `aggregate` does not combine adjustment entries; verify that `source_rows` retain separate entries.
- **Work Unit Limits**: Use `inspect` to monitor remaining work units before proceeding.
- **Dictionary Dependency**: If `dictionary_attached` is missing, `map_lines` cannot proceed, requiring `load_dictionary` first.
- **Single-Use Processing**: Void the candidate if any tool is reapplied without missing prerequisites.