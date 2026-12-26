# Generate Store Totals per Period and Reporting Line

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate store totals (`store_totals`) grouped by period and reporting line, satisfying the deliverable requirement of "one signed total per period, store and reporting line".

## Possible Strategies
1. Load account dictionary to enable account-level mapping
2. Expand missing period and account groups
3. Index accounts to link source data to reporting lines
4. Map source rows to reporting lines
5. Aggregate mapped data into store totals by period/store/reporting line

## Retrieved Lessons
- Use `expand_group` for period and account expansion when required
- Leverage `index_accounts` and `map_lines` for reporting line assignment
- Apply `aggregate` to produce `store_totals` from mapped rows
- Ensure all group expansions are complete before mapping/ aggregation

## Execution Checklist
1. **Load Dictionary**: Execute `load_dictionary` to attach account dictionary (required for mapping)
   - Verify `dictionary_attached` appears in `available_outputs`

2. **Expand Period**: Apply `expand_period` to open period group
   - Confirm `period_expanded` is in `available_outputs`

3. **Expand Account**: Apply `expand_account` to open account group
   - Confirm `account_expanded` is in `available_outputs`

4. **Index Accounts**: Run `index_accounts` to create `account_index`
   - Verify `account_index` appears in `available_outputs`

5. **Map Lines**: Execute `map_lines` to assign reporting lines to postings
   - Confirm `mapped_rows` is in `available_outputs`

6. **Aggregate Totals**: Apply `aggregate` to produce `store_totals` grouped by period/store/reporting line
   - Verify `store_totals` appears in `available_outputs`

7. **Publish**: Submit worksheet using `publish` when all totals are ready
   - Confirm publication succeeds with `store_totals` as deliverable

## Cautions
- Cannot reuse operations after required outputs are already present
- Requires all group expansions (period/account) before mapping
- Aggregation depends on complete mapped data
- Work units: 6 available (consumes 5: 2 expands + 1 index + 1 map + 1 aggregate)
- Remaining calls: 8 available (consumes 7: 1 load + 2 expands + 1 index + 1 map + 1 aggregate + 1 publish)

Current observations and environment feedback always override this skill.