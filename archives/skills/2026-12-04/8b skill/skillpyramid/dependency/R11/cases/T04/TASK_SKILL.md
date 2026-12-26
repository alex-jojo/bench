# Generate Store Totals

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Automate financial reporting by expanding store groups, mapping reporting lines, and aggregating totals per period, store, and reporting line.

## Possible Strategies
1. Expand store group using `expand_store` to unlock source data
2. Load account dictionary for mapping
3. Index accounts to link source data to supplier keys
4. Map lines to assign reporting lines to postings
5. Aggregate totals by period, store, and reporting line
6. Publish final store_totals output

## Retrieved Lessons
- Use `expand-group-output` for group expansion when missing
- Load dictionary before mapping operations
- Ensure all prerequisites (dictionary, indexes) are available before aggregation
- Avoid redundant tool applications by checking available_outputs first

## Execution Checklist
1. **Check Store Expansion**: 
   - If `store_expanded` not in available_outputs, execute `expand_store`
   - Verify `store_expanded` appears in available_outputs

2. **Load Dictionary**: 
   - If `dictionary_attached` not present, execute `load_dictionary`
   - Confirm `dictionary_attached` is in available_outputs

3. **Index Accounts**: 
   - Execute `index_accounts` to create `account_index`
   - Verify `account_index` appears in available_outputs

4. **Map Lines**: 
   - Execute `map_lines` to generate `mapped_rows`
   - Confirm `mapped_rows` appears in available_outputs

5. **Aggregate Totals**: 
   - Execute `aggregate` to produce `store_totals`
   - Verify `store_totals` appears in available_outputs

6. **Publish Results**: 
   - Execute `publish` to submit worksheet with `store_totals`
   - Confirm publication succeeds with no missing prerequisites

## Cautions
- Monitor work units (7 available) and call limits (9 remaining)
- Avoid redundant expansions if groups are already available
- Ensure all required outputs (dictionary, indexes) are present before aggregation
- Do not apply operations with missing prerequisites to prevent voiding the candidate
- Check available_outputs before each tool application to avoid unnecessary calls

Current observations and environment feedback always override this skill.