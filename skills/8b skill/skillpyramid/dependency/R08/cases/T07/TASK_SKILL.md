# Reporting-Line Mapping Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce `mapped_rows` by loading the account dictionary, expanding necessary groups, indexing source accounts, and mapping reporting lines to fulfill the reporting deliverable.

## Possible Strategies
1. **Load the dictionary** (`load_dictionary`) to attach the account dictionary to the workbook.  
2. **Expand the store group** (`expand_store`) to unlock store-level keys for mapping.  
3. **Index source accounts** (`index_accounts`) to link accounts to supplier record keys.  
4. **Map lines** (`map_lines`) to assign reporting lines to original postings using the dictionary and index.  
5. **Publish** (`publish`) the `mapped_rows` output once all prerequisites are satisfied.

## Retrieved Lessons
- **Dependency-r08-r05**: Dictionary loading and group expansion are prerequisites for mapping.  
- **Dependency-r08-r06**: Group expansions (e.g., `expand_store`) must precede indexing and mapping.  
- **Dependency-r08-r17**: The account dictionary must be attached before mapping lines.  
- **Dependency-r08-r11**: Account expansion requires prior indexing and dictionary attachment (critical for validity).  

## Execution Checklist
1. **Check `dictionary_attached`**: If missing, execute `load_dictionary`.  
2. **Expand store group**: Use `expand_store` to generate `store_expanded` (required for mapping).  
3. **Index accounts**: Run `index_accounts` to produce `account_index` (links accounts to keys).  
4. **Map lines**: Execute `map_lines` with `account_index` and `dictionary_attached` to generate `mapped_rows`.  
5. **Publish**: Use `publish` to submit `mapped_rows` if all prerequisites are met and `available_outputs` includes `mapped_rows`.  

## Cautions
- **Single-use**: Reusing `expand_store` or `load_dictionary` voids the workflow.  
- **Prerequisites**: Ensure `dictionary_attached` and `store_expanded` are available before mapping.  
- **Resource limits**: Verify `remaining_calls` and `work_units` before each operation (e.g., 6 calls and 4 work units available).  
- **Irreversibility**: Failed expansions or missing prerequisites permanently void the candidate.  

Current observations and environment feedback always override this skill.