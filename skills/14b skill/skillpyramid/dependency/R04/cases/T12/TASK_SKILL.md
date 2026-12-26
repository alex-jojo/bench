# Map Lines with Prerequisites  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Data-mapping workflow to deliver `mapped_rows` by ensuring prerequisite expansions and dictionary attachment are in place before applying `map_lines`.  

## Possible Strategies  
1. **Verify prerequisites**: Confirm `dictionary_attached` (already in starting_stock) and unlock `source_rows` via `expand_period` if missing.  
2. **Expand period group**: If `period_expanded` is missing, apply `expand_period` to unlock `source_rows`.  
3. **Apply mapping**: Use `map_lines` to assign reporting lines to postings once `source_rows` is available.  
4. **Publish**: Submit the worksheet when `mapped_rows` is present and no further operations are required.  

## Retrieved Lessons  
- **group-expansion-sequence-for-data-unlocking**: Sequential expansion of nested groups (store → account → period) ensures data accessibility.  
- **dependency-r04-r05**: `map_lines` requires `load_dictionary` (already satisfied) and `expand_period` to unlock `source_rows`.  
- **dependency-r04-r20**: Avoid mapping operations if `source_rows` is the deliverable, but here `mapped_rows` is required, so `map_lines` is necessary after unlocking `source_rows`.  

## Execution Checklist  
1. **Inspect** the worksheet to confirm `dictionary_attached` is present (already in starting_stock).  
2. **Check for `source_rows`**: If missing, apply `expand_period` to unlock it.  
3. **Apply `map_lines`**: Once `source_rows` is available, use `map_lines` to produce `mapped_rows`.  
4. **Publish**: Confirm `mapped_rows` is in `available_outputs` and submit via `publish`.  

## Cautions  
- Do not apply `aggregate` unless `store_totals` is explicitly required.  
- Ensure `source_rows` is fully unlocked before mapping to avoid voiding the candidate.  
- Respect work unit limits: `expand_period` and `map_lines` each consume 1 work unit (total 3 available).  
- If `source_rows` remains missing after `expand_period`, investigate potential nesting dependencies (e.g., `expand_account`).  

Current observations and environment feedback always override this skill.