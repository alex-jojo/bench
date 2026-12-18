# Generate Store Totals for Period-Store-Reporting Line Aggregation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce `store_totals` output for period-store-reporting-line aggregation by loading the account dictionary, expanding required groups, mapping source data, and aggregating results.

## Possible Strategies
1. Load the account dictionary to enable mapping operations
2. Expand period and store groups to unlock source data
3. Map source rows to reporting lines using dictionary linkage
4. Aggregate mapped data into store_totals using grouping keys
5. Publish the final deliverable

## Retrieved Lessons
- **dependency-r12-r07**: Dictionary-mapped data is required for store totals generation
- **dependency-r12-r08**: Group expansions (period/store) enable source_rows for mapping
- **dependency-r12-r10**: Mapping workflow requires dictionary attachment and group expansions
- **dependency-r12-r01**: Dictionary attachment is prerequisite for account expansion

## Execution Checklist
1. **Load Dictionary**  
   - Use `load_dictionary` if `dictionary_attached` not in `available_outputs`  
   - Verify `dictionary_attached` appears in `available_outputs` after execution  

2. **Expand Groups**  
   - Call `expand_period` to open period group  
   - Call `expand_store` to open store group  
   - Confirm `source_rows` becomes available via `inspect`  

3. **Map Lines**  
   - Execute `map_lines` to assign reporting lines to postings  
   - Validate `mapped_rows` appears in `available_outputs`  

4. **Aggregate Totals**  
   - Run `aggregate` using `mapped_rows` and `store_expanded` grouping  
   - Confirm `store_totals` appears in `available_outputs`  

5. **Publish Deliverable**  
   - Call `publish` when `store_totals` meets target requirements  
   - Finalizes the work order immediately  

## Cautions
- Missing `dictionary_attached` voids all subsequent operations  
- Group expansions (`expand_period`/`expand_store`) must precede mapping  
- Work units limit requires optimal ordering (6 units available)  
- Publication ends the order immediately upon submission  
- Ensure `account_index` is available in `starting_stock` or `available_outputs`  

Current observations and environment feedback always override this skill.