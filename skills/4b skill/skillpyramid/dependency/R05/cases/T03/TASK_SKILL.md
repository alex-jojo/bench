# Reporting-line Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Worksheet-processing task to assign reporting lines to source accounts by expanding account groups, loading dictionaries, and publishing results.

## Possible Strategies
1. **Expand account group** to access source rows.
2. **Load account dictionary** to enable mapping.
3. **Expand store** to ensure source_rows and store_expanded are available.
4. **Map lines** to assign reporting lines to postings.
5. **Publish** when mapped_rows is produced.

## Retrieved Lessons
- **dependency-r05-r06**: Requires `index_accounts`, `load_dictionary`, and `map_lines` in sequence for mapped_rows.
- **dependency-r05-r08**: Expanding account, period, and store groups unlocks source_rows for publication.
- **dependency-r05-r19**: `load_dictionary` is mandatory for `dictionary_attached` to enable mapping.

## Execution Checklist
1. **Expand account group** (`expand_account`) to access source_rows and store_expanded.  
2. **Load account dictionary** (`load_dictionary`) to attach the dictionary.  
3. **Expand store** (`expand_store`) to ensure source_rows and store_expanded are available.  
4. **Map lines** (`map_lines`) to assign reporting lines to postings.  
5. **Publish** (`publish`) when `mapped_rows` is produced and all prerequisites are met.  

**State Checks**:  
- Confirm `dictionary_attached` is present after `load_dictionary`.  
- Ensure `source_rows` and `store_expanded` are available before `map_lines`.  
- Validate `mapped_rows` is generated before publishing.  

**Decision Points**:  
- If `account_expanded` or `period_expanded` are already present, skip expansions.  
- If `mapped_rows` is not generated after `map_lines`, recheck prerequisites.  

## Cautions
- Avoid reapplying already-performed operations (e.g., `expand_account` after it’s used).  
- Ensure `load_dictionary` is called before `map_lines` to avoid missing prerequisites.  
- Use `inspect` to verify available outputs before publishing.  
- Publication is valid only when `mapped_rows` is present and all steps are completed.  

Current observations and environment feedback always override this skill.