# Ledger Close: Period-Store Aggregation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Perform financial data aggregation per period and store, leveraging hierarchical grouping, dictionary mapping, and minimal work unit usage.

## Possible Strategies
1. Expand store group to materialize store_expanded.
2. Load account dictionary to enable mapping.
3. Map reporting lines using expanded account data.
4. Aggregate totals by period and store.
5. Publish results once deliverable criteria are met.

## Retrieved Lessons
- **Hierarchical grouping**: Expand period, store, and account groups in sequence (period → store → account) to ensure dependency chains.
- **Dictionary attachment**: Use `load_dictionary` to attach the account dictionary if not pre-loaded.
- **Minimal calls**: Focus on required expansions and mappings to avoid redundant operations.
- **Publication trigger**: `publish` is valid after all required outputs (e.g., `store_expanded`, `dictionary_attached`, `mapped_rows`) are materialized.

## Execution Checklist
1. **Expand store group** (`expand_store`) to generate `store_expanded` (required for period-store grouping).
2. **Load dictionary** (`load_dictionary`) to attach the account dictionary (`dictionary_attached`), enabling mapping.
3. **Expand account group** (`expand_account`) to generate `account_expanded` (required for mapping lines).
4. **Map lines** (`map_lines`) to assign reporting lines to source accounts (requires `dictionary_attached` and `account_expanded`).
5. **Aggregate totals** (`aggregate`) to produce `store_totals` (required output for publication).
6. **Publish** (`publish`) once all prerequisites are met, confirming the worksheet meets deliverable criteria.

## Cautions
- **Avoid reapplying operations**: Reusing already performed tools (e.g., `index_accounts`, `aggregate`) voids the candidate.
- **Verify prerequisites**: Ensure `store_expanded`, `dictionary_attached`, and `account_expanded` exist before proceeding.
- **Resource efficiency**: Use minimal work units by focusing on required steps (e.g., skip `index_accounts` if not needed).
- **Order dependency**: Expand groups in sequence (period → store → account) to maintain valid dependencies.

Current observations and environment feedback always override this skill.