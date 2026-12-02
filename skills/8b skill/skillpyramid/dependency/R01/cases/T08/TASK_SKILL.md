# Year-End Adjustment Aggregation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Aggregate store totals per period, store, and reporting line while preserving year-end adjustment batch entries, using the provided starting_stock and available tools.

## Possible Strategies
1. Load the account dictionary to enable mapping
2. Index source accounts to supplier keys
3. Assign reporting lines to postings
4. Aggregate totals using the required grouping keys
5. Publish the final worksheet with preserved adjustment entries

## Retrieved Lessons
- **load_dictionary** is required to attach the account dictionary (retrieved from dependency-r01-r07)
- **index_accounts** must precede **map_lines** to create the account index (from dependency-r01-r07)
- **map_lines** produces the required **mapped_rows** output (from dependency-r01-r17)
- **aggregate** generates the final **store_totals** output (from dependency-r01-r07)
- **publish** finalizes the worksheet with proper validation (from expand-group-publish)

## Execution Checklist
1. **Load Dictionary**: 
   - Use `load_dictionary` to attach the account dictionary
   - Verify `dictionary_attached` appears in `available_outputs`

2. **Index Accounts**: 
   - Execute `index_accounts` to build the batch index
   - Confirm `account_index` is present in `available_outputs`

3. **Map Lines**: 
   - Apply `map_lines` to assign reporting lines to postings
   - Ensure `mapped_rows` appears in `available_outputs`

4. **Aggregate Totals**: 
   - Use `aggregate` to produce store totals with required grouping
   - Validate `store_totals` is generated with proper signing

5. **Publish**: 
   - Submit the worksheet using `publish`
   - Confirm `publication_accepted: true` and `task_success: true`

## Cautions
- Ensure aggregation keys match the required grouping (period, store, reporting line)
- Verify year-end adjustments remain as separate entries in the output
- Do not perform redundant expansions since starting_stock already includes expanded groups
- Monitor work units (4 available) and remaining calls (6) to optimize resource use
- Confirm all initially_missing_outputs are resolved before publishing

Current observations and environment feedback always override this skill.