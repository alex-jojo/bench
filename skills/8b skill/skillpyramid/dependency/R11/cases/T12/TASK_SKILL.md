# Map Reporting Lines from Postings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign reporting lines to original postings using existing account expansion and dictionary attachment to generate `mapped_rows` for year-end adjustments, preserving separate entries with equal signed amounts.

## Possible Strategies
1. Confirm `account_expanded` and `dictionary_attached` are available from starting_stock
2. Use `map_lines` with `account_index` to assign reporting lines to source accounts
3. Validate output meets preservation requirements before publication

## Retrieved Lessons
- **dependency-r11-r17**: Use existing account expansion and dictionary attachment to avoid redundant group expansion
- **direct-group-expansion**: Skip account expansion since it's already in starting_stock
- **dependency-r11-r06**: Prioritize loading dictionary and indexing accounts before line mapping

## Execution Checklist
1. **Inspect Available Outputs**:  
   Use `inspect` to confirm `account_expanded`, `account_index`, and `dictionary_attached` are present in available_outputs

2. **Map Lines to Postings**:  
   Execute `map_lines` with:  
   - `account_index` (from starting_stock)  
   - `dictionary_attached` (from starting_stock)  
   This produces `mapped_rows` containing original postings with assigned reporting lines

3. **Verify Preservation Requirements**:  
   Check `mapped_rows` contains:  
   - Separate entries for year-end adjustments  
   - Equal signed amounts for preserved entries  
   - No unintended aggregation (ensure `store_totals` is not generated)

4. **Publish Final Output**:  
   Use `publish` when worksheet contains valid `mapped_rows` matching deliverable requirements

## Cautions
- **No Redundant Expansion**: Skip `expand_account` since `account_expanded` is already available  
- **Prevent Aggregation**: Avoid using `aggregate` which produces incompatible `store_totals`  
- **Validate Order**: Ensure `map_lines` is executed after `dictionary_attached` and `account_index` are confirmed  
- **Check Work Units**: Confirm 3 work units remain for mapping operation (cost: 1 work unit)  
- **Monitor Calls**: Ensure 5 calls remain for inspection and publication steps  

Current observations and environment feedback always override this skill.