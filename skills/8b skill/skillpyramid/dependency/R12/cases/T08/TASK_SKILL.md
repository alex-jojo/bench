# Generate Store Totals via Dictionary Mapping

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce `store_totals` by mapping source data to reporting lines using an attached dictionary and aggregating results per period, store, and reporting line.

## Possible Strategies
1. Load the account dictionary to enable mapping
2. Map source rows to reporting lines using `map_lines`
3. Aggregate mapped data into store totals using `aggregate`
4. Publish the final deliverable

## Retrieved Lessons
- **dependency-r12-r07**: Use dictionary-mapped data for store totals generation
- **dependency-r12-r10**: Ensure dictionary loading precedes mapping operations
- **dependency-r12-r08**: Expand groups for direct publication when dictionary is attached

## Execution Checklist
1. **Check dictionary attachment**:  
   - If `dictionary_attached` not in `available_outputs`, call `load_dictionary`
   - Verify `dictionary_attached` appears in `available_outputs` via `inspect`

2. **Map source rows**:  
   - Confirm `source_rows` is available (already in `starting_stock`)  
   - Execute `map_lines` to generate `mapped_rows`  
   - Validate `mapped_rows` appears in `available_outputs` via `inspect`

3. **Aggregate results**:  
   - Call `aggregate` to produce `store_totals` using `mapped_rows` and `store_expanded`  
   - Confirm `store_totals` appears in `available_outputs` via `inspect`

4. **Publish deliverable**:  
   - Execute `publish` when worksheet meets requirements  
   - Verify publication succeeds and order ends

## Cautions
- **Prerequisite validation**:  
  - Require `account_index` in `starting_stock` or `available_outputs`  
  - Cannot proceed without `dictionary_attached`  
  - Ensure `store_expanded` is available for aggregation

- **Resource management**:  
  - Use 1 call for `load_dictionary`, 1 for `map_lines`, 1 for `aggregate`, 1 for `publish`  
  - Reserve 1 call for error checks (`inspect`)  
  - Total: 4 calls (within 6 remaining)

- **Data preservation**:  
  - Maintain separate entries for year-end adjustments  
  - Ensure aggregation keys match reporting requirements (period/store/reporting line)

Current observations and environment feedback always override this skill.