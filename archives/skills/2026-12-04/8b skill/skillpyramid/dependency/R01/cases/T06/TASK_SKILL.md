# Store Totals Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate and publish store-level totals by period with reporting line breakdown using group expansions, mapping, and aggregation.

## Possible Strategies
1. Expand the store group to enable store-level aggregation
2. Load the account dictionary for validation
3. Index accounts to create proper linkage
4. Map source data to reporting lines
5. Aggregate totals by period, store, and reporting line
6. Publish the completed store_totals output

## Retrieved Lessons
- **Expand Group and Publish**: Use the expand-group-publish skill to expand the store group and publish the worksheet (dependency-r01-r02)
- **Store Totals Sequence**: Follow the load_dictionary → map_lines → aggregate → publish sequence (dependency-r01-r07)
- **Reporting Line Mapping**: Use map_lines with proper group expansion before aggregation (dependency-r01-r17)

## Execution Checklist
1. **Confirm Period Expansion**: Verify period_expanded is available from starting stock
2. **Expand Store Group**: Use expand-group-publish to expand store group (produces store_expanded)
3. **Load Dictionary**: Attach account dictionary (load_dictionary)
4. **Index Accounts**: Build batch index linking source accounts to supplier record keys (index_accounts)
5. **Map Lines**: Assign reporting lines to original postings (map_lines)
6. **Aggregate Totals**: Compute totals for requested grouping keys (aggregate)
7. **Publish Output**: Submit worksheet with store_totals when available

## Cautions
- Ensure store_expanded is available before mapping lines
- Verify dictionary_attached and account_index are present before mapping
- Monitor work units (6 available) and remaining calls (8)
- Avoid redundant expansions - only expand necessary groups
- Confirm all prerequisites are met before aggregation
- Publish only when store_totals is available in available_outputs

Current observations and environment feedback always override this skill.