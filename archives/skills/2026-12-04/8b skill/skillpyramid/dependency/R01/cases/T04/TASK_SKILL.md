# Store Totals Publication Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate signed store totals per period and reporting line by expanding required groups, mapping source lines to reporting structure, and aggregating data.

## Possible Strategies
1. Expand period and store groups using `expand-group-publish` to establish grouping keys
2. Load account dictionary to enable mapping
3. Map source rows to reporting lines using `map_lines`
4. Index accounts to link source data to reporting structure
5. Aggregate data using `aggregate` to produce store_totals
6. Publish final worksheet with signed totals

## Retrieved Lessons
- **Expand Group and Publish**: Use `expand-group-publish` for period/store expansion (dependency-r01-r02)
- **Dictionary Attachment**: Load dictionary before mapping (dependency-r01-r07)
- **Reporting Line Mapping**: Use `map_lines` with account index (dependency-r01-r17)
- **Aggregation Sequence**: Load dictionary → map lines → aggregate → publish (dependency-r01-r07)

## Execution Checklist
1. **Verify Base Worksheet**: Confirm `base_worksheet` is available in `available_outputs`
2. **Expand Groups**:
   - Execute `expand_period` to produce `period_expanded`
   - Execute `expand_store` to produce `store_expanded`
3. **Load Dictionary**: Use `load_dictionary` to attach account dictionary
4. **Map Lines**: Apply `map_lines` with `account_index` to produce `mapped_rows`
5. **Index Accounts**: Use `index_accounts` to build batch index
6. **Aggregate Totals**: Run `aggregate` to generate `store_totals`
7. **Publish**: Use `publish` when `store_totals` is available in `available_outputs`

## Cautions
- Missing group expansions invalidate aggregation
- Account indexing requires dictionary attachment
- Aggregation consumes work units; optimize sequence
- Publish only when all grouping keys (period, store) are present
- Verify `store_totals` contains signed totals per period/store/reporting line before final submission