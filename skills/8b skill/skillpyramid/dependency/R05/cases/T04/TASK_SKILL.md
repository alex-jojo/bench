# Generate Store Totals per Period and Reporting Line

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce signed store totals per period, store, and reporting line by sequentially applying dictionary attachment, group expansion, line mapping, and aggregation.

## Possible Strategies
1. Load account dictionary to enable mapping operations
2. Expand account/period/store groups to unlock source data
3. Map original postings to reporting lines using dictionary linkage
4. Aggregate mapped data into store-level totals
5. Verify all prerequisites before final publication

## Retrieved Lessons
- **dependency-r05-r07**: Dictionary attachment is critical prerequisite for mapping and aggregation
- **expand-groups-for-source-rows**: Group expansions must occur before accessing source data
- **dependency-r05-r06**: Mapping requires dictionary attachment and produces mapped_rows
- **dependency-r05-r15**: Store expansion enables mapping for totals generation

## Execution Checklist
1. **Load Dictionary**  
   - Use `load_dictionary` to attach account dictionary  
   - Verify `dictionary_attached` appears in `available_outputs` via `inspect`  

2. **Expand Groups**  
   - Call `expand_account` to produce `account_expanded`  
   - Call `expand_period` to produce `period_expanded`  
   - Call `expand_store` to produce `store_expanded`  
   - Confirm all group expansions succeed via `inspect`  

3. **Map Reporting Lines**  
   - Execute `map_lines` to assign reporting lines using `store_expanded`  
   - Validate `mapped_rows` appears in `available_outputs` via `inspect`  

4. **Aggregate Totals**  
   - Call `aggregate` to produce `store_totals` from `mapped_rows`  
   - Ensure `store_totals` appears in `available_outputs` via `inspect`  

5. **Final Publication**  
   - Use `publish` to submit `store_totals` as final deliverable  
   - Confirm publication succeeds with valid `store_totals` in `available_outputs`  

## Cautions
- Dictionary attachment is mandatory prerequisite for all downstream operations
- Group expansions must occur before mapping or aggregation
- Aggregation requires complete `mapped_rows` input
- Publication only possible with valid `store_totals` output
- Any step failure voids the candidate due to single-use processing rules
- Work unit limit: Max 4 calls (load_dictionary + 3 expansions + 1 aggregate + 1 publish = 6 calls, but optimize by reusing existing expansions)

Current observations and environment feedback always override this skill.