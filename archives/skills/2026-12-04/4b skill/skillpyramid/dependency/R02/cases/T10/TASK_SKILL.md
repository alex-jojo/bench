# Ledger Close: Per Period, Store, and Reporting Line

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Perform data aggregation and grouping operations to generate period-specific store totals with reporting line granularity, leveraging pre-existing indices and dictionaries.

## Possible Strategies
1. **Expand Groups**: Apply `expand_period` and `expand_store` to materialize period and store groupings, as these are missing from the starting stock.
2. **Map Reporting Lines**: Use `map_lines` with the pre-existing `account_index` to assign reporting lines after expanding the account group.
3. **Aggregate Data**: Apply `aggregate` to generate `store_totals` by period-store-reporting-line dimensions.
4. **Publish**: Submit the worksheet once `store_totals` is validated.

## Retrieved Lessons
- **Group Expansion Sequence**: Expand `period` and `store` groups first to align data for aggregation (data-processing-and-publication-workflow).
- **Account Mapping**: Use `map_lines` after `expand_account` and `index_accounts` to ensure accurate reporting line assignment (dependency-r02-r05).
- **Aggregation Constraints**: Apply `aggregate` only after all grouping and mapping steps are complete (dependency-r02-r07).

## Execution Checklist
1. **Check Prerequisites**: Ensure `account_index` and `dictionary_attached` are available (already in starting stock).
2. **Expand Groups**: 
   - If `account_expanded` is missing, apply `expand_account`.
   - Apply `expand_period` and `expand_store` to materialize grouping keys.
3. **Map Lines**: Use `map_lines` to assign reporting lines after account expansion.
4. **Aggregate**: Run `aggregate` to generate `store_totals` for period-store-reporting-line dimensions.
5. **Publish**: Submit the worksheet via `publish` once `store_totals` is validated.

## Cautions
- **Single-Use Tools**: Avoid reapplying `expand_period`, `expand_store`, or `aggregate` if already performed.
- **Prerequisite Checks**: Ensure `account_expanded` is available before `map_lines` and `aggregate`.
- **Work Unit Limits**: Monitor remaining work units (5) to avoid exceeding constraints.
- **Publication Conditions**: Only publish when `store_totals` meets dimensional requirements and is explicitly available.

Current observations and environment feedback always override this skill.