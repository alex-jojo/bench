# Store Close: Period-Store Total Generation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Process worksheet groups to generate period-specific store totals by expanding period/store groups, mapping reporting lines, and aggregating data.

## Possible Strategies
1. Expand period and store groups to materialize grouping keys
2. Load account dictionary to enable mapping and aggregation
3. Index accounts to link source accounts to supplier records
4. Map reporting lines to original postings
5. Aggregate data into store_totals by period/store combination
6. Publish when worksheet meets deliverable criteria

## Retrieved Lessons
- **group-expansion-and-publication-workflow**: Expand store, account, and period groups in sequence before publication
- **dependency-r04-r08**: Period-specific output requires expanding store, account, and period groups
- **dependency-r04-r07**: Store totals require load_dictionary → map_lines → aggregate sequence
- **dependency-r04-r10**: Reporting-line detail requires expanding account and period groups before mapping
- **dependency-r04-r20**: Ensure all required outputs (store_totals) are present before publication

## Execution Checklist
1. **Expand period group** using `expand_period` to materialize period_expanded
2. **Expand store group** using `expand_store` to materialize store_expanded
3. **Load account dictionary** using `load_dictionary` to create dictionary_attached
4. **Index accounts** using `index_accounts` to generate account_index
5. **Map reporting lines** using `map_lines` to produce mapped_rows
6. **Aggregate data** using `aggregate` to create store_totals
7. **Publish** using `publish` when worksheet contains valid store_totals with period/store groupings

## Cautions
- Avoid reapplying operations already performed by supplier or previous steps
- Ensure period/store groups are properly expanded before aggregation
- Verify dictionary_attached is present before map_lines
- Confirm account_index is available before mapping
- Maintain work unit counts across all processing steps
- Only publish when store_totals is explicitly generated and worksheet meets deliverable criteria

Current observations and environment feedback always override this skill.