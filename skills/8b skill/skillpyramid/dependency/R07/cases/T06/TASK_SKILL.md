# Store Totals Aggregation Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate signed store totals per period and reporting line by expanding groups, mapping source data, and aggregating results.

## Possible Strategies
1. Expand store group to unlock store-level aggregation (required for period/store granularity)
2. Load account dictionary to enable mapping operations
3. Build account index to link source accounts to reporting lines
4. Map source postings to reporting lines with period/store context
5. Aggregate mapped data into signed store totals
6. Publish final output when all requirements are met

## Retrieved Lessons
- **Dependency-r07-r07**: Must follow index_accounts → map_lines → aggregate sequence for valid totals
- **Dependency-r07-r20**: Store expansion unlocks source_rows critical for mapping
- **Dependency-r07-r18**: Store expansion must precede publication to satisfy deliverable requirements
- **Dependency-r07-r06**: Dictionary attachment is prerequisite for mapping operations

## Execution Checklist
1. **Verify period_expanded availability** (already in starting_stock)
2. **Expand store group** (call `expand_store`) to produce `store_expanded`
3. **Load account dictionary** (call `load_dictionary`) to produce `dictionary_attached`
4. **Index accounts** (call `index_accounts`) to produce `account_index`
5. **Map lines** (call `map_lines`) to produce `mapped_rows` with reporting line assignments
6. **Aggregate** (call `aggregate`) to produce `store_totals` with period/store granularity
7. **Publish** (call `publish`) when worksheet contains signed totals and meets deliverable requirements

## Cautions
- Ensure all group expansions (store, account, period) are completed before aggregation
- Verify dictionary attachment before mapping operations
- Monitor work units (6 available) and call limits (8 remaining)
- Confirm aggregation parameters account for signed amounts
- Do not skip `index_accounts` or `map_lines` as they are prerequisites for totals
- If publication fails, verify all required outputs (`store_expanded`, `dictionary_attached`, `account_index`, `mapped_rows`) are present