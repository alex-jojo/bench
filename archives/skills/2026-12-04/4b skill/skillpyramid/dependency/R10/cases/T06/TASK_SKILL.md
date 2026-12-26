# Period-Store-Reporting Aggregation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Perform hierarchical data aggregation for store totals per period and reporting line, leveraging pre-loaded store expansions and required tools.

## Possible Strategies
1. Expand period group to enable period-specific aggregation.
2. Map reporting lines using account indexing and expanded account data.
3. Aggregate totals using period and store groupings.

## Retrieved Lessons
- **expand_period**: Required to materialize period_expanded for period-specific totals.
- **map_lines**: Needs account_index and account_expanded (generated via expand_account and index_accounts).
- **aggregate**: Produces store_totals by combining period and store groupings.

## Execution Checklist
1. **Check for period_expanded**: If missing, apply `expand_period` to generate it.
2. **Check for account_expanded**: If missing, apply `expand_account` to generate it.
3. **Check for account_index**: If missing, apply `index_accounts` to generate it.
4. **Check for mapped_rows**: If missing, apply `map_lines` to assign reporting lines.
5. **Check for store_totals**: If missing, apply `aggregate` to produce totals.
6. **Publish**: Submit worksheet via `publish` once store_totals is available.

## Cautions
- Avoid redundant expansions (e.g., store is already expanded in starting stock).
- Ensure `map_lines` precedes `aggregate` to align reporting lines with groupings.
- Monitor work units and calls to stay within resource limits.
- If `dictionary_attached` is present (from starting stock), it may reduce the need for `load_dictionary`.

Current observations and environment feedback always override this skill.