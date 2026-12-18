# Generate Store Totals from Base Worksheet

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `store_totals` by mapping source data to reporting lines and aggregating results, leveraging dictionary loading and account indexing to meet the deliverable requirements.

## Possible Strategies
1. Load the account dictionary to enable mapping operations
2. Index accounts to link source data to supplier keys
3. Map original postings to reporting lines using the account index
4. Aggregate mapped data into store-level totals by period and reporting line
5. Publish the final `store_totals` output

## Retrieved Lessons
- **dependency-r02-r07**: Indexed mapping workflow for totals generation
- **sequential-account-expansion**: Group expansion sequence principles
- **dependency-r02-r08**: Prerequisite loading for group expansions

## Execution Checklist
1. **Load Dictionary**: Use `load_dictionary` to attach the account dictionary (required for indexing)
2. **Index Accounts**: Apply `index_accounts` to create the account index (prerequisite for mapping)
3. **Map Lines**: Execute `map_lines` with the account index to assign reporting lines
4. **Aggregate Totals**: Run `aggregate` to compute totals by period, store, and line
5. **Publish**: Submit the worksheet for delivery once `store_totals` is confirmed in `available_outputs`

## Cautions
- Ensure all prerequisites (dictionary, index) are completed before mapping
- Verify `store_totals` appears in `available_outputs` before publishing
- Work units are limited (7 available); optimize step order to avoid exceeding limits
- Do not reuse operations already performed by the supplier or during this order
- Confirm `mapped_rows` is available before aggregation
- Check remaining calls (9 available) to avoid exceeding the limit

Current observations and environment feedback always override this skill.