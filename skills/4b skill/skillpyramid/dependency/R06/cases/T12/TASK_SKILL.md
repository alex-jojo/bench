# Map Lines for Reporting Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign reporting lines to original postings using the attached dictionary and existing worksheet data, preserving year-end adjustment batch entries.

## Possible Strategies
1. Expand period and store groups to materialize source data (period_expanded, store_expanded).  
2. Apply `map_lines` using the attached dictionary and account index to generate `mapped_rows`.  
3. Validate that `mapped_rows` contains reporting lines for all source postings, maintaining batch integrity.

## Retrieved Lessons
- **`map_lines` requires `account_index` and `store_expanded`** (dependency-r06-r10).  
- **`expand_period` and `expand_store` are critical** to unlock source_rows when missing (dependency-r06-r10).  
- **`dictionary_attached` is essential** for mapping definitions (dependency-r06-r05).  

## Execution Checklist
1. **Check dictionary attachment**: Confirm `dictionary_attached` is present (already in starting_stock).  
2. **Expand period group**: Use `expand_period` to generate `period_expanded` (required for `map_lines`).  
3. **Expand store group**: Use `expand_store` to generate `store_expanded` (required for `map_lines`).  
4. **Apply `map_lines`**: Use `map_lines` with `account_index` and `store_expanded` to produce `mapped_rows`.  
5. **Validate output**: Ensure `mapped_rows` contains reporting lines for all source postings, preserving batch entries.  

## Cautions
- **Avoid reapplying `map_lines`** if already executed (irreversible).  
- **Ensure `dictionary_attached` is present** before mapping; otherwise, `map_lines` fails.  
- **Do not skip expansions** if `source_rows` are missing (as per initial observation).  
- **Publication is only valid** when `mapped_rows` are present and no irreversible failures occur.  

Current observations and environment feedback always override this skill.