# Generate Store Totals for Period/Store/Reporting Line

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `store_totals` output satisfying the deliverable "Deliver one signed total per period, store and reporting line" while preserving year-end adjustment batch entries.

## Possible Strategies
1. Load account dictionary to establish mapping framework
2. Index accounts to create account_index linking source accounts to reporting lines
3. Map source_rows to reporting lines using dictionary and account_index
4. Aggregate mapped_rows with store_expanded to produce store_totals

## Retrieved Lessons
- Use `load_dictionary` to attach account dictionary for mapping (from dependency-r11-r06)
- Index accounts with `index_accounts` to create mapping framework (from dependency-r11-r17)
- Map lines with `map_lines` to assign reporting lines to postings (from dependency-r11-r17)
- Aggregate with `aggregate` using store_expanded as grouping foundation (from dependency-r11-r07)

## Execution Checklist
1. **Load Dictionary**: 
   - Check if `dictionary_attached` exists in available_outputs
   - If missing, execute `load_dictionary` (costs 1 call, 1 work unit)
   
2. **Index Accounts**: 
   - Verify `dictionary_attached` is present
   - Execute `index_accounts` (costs 1 call, 1 work unit)
   - Confirm `account_index` appears in available_outputs

3. **Map Lines**: 
   - Ensure `source_rows` and `account_index` are available
   - Execute `map_lines` (costs 1 call, 1 work unit)
   - Validate `mapped_rows` appears in available_outputs

4. **Aggregate Totals**: 
   - Confirm `store_expanded` (from starting_stock) and `mapped_rows` are present
   - Execute `aggregate` (costs 1 call, 1 work unit)
   - Verify `store_totals` appears in available_outputs

5. **Publish**: 
   - Check `store_totals` matches deliverable requirements
   - Execute `publish` (costs 0 calls, 0 work units)

## Cautions
- Ensure adjustment batch entries remain unaggregated by verifying aggregation occurs only on mapped_rows
- Confirm `store_expanded` from starting_stock is used, not re-expanded
- Monitor work units (4 total available) for processing steps
- Validate all prerequisites exist before executing aggregation
- Preserve year-end adjustments by ensuring they appear in final `store_totals` as separate entries

Current observations and environment feedback always override this skill.