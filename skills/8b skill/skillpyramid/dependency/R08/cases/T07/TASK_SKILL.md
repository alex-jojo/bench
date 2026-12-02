# Reporting-Line Assignment Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign reporting lines to original postings to produce `mapped_rows` when `account_expanded` and `period_expanded` are available in `starting_stock`.

## Possible Strategies
1. Load the account dictionary to enable mapping
2. Index accounts using `index_accounts` to create `account_index`
3. Map lines to original postings using `map_lines`
4. Publish `mapped_rows` once completed

## Retrieved Lessons
- **Dictionary Attachment**: Always load the account dictionary first (`load_dictionary`) to enable mapping operations.
- **Index Accounts**: Use `index_accounts` to create `account_index` from `source_rows` and `account_expanded`.
- **Mapping Prerequisites**: Ensure `source_rows` are accessible from `base_worksheet` before mapping.
- **Publication**: Use `publish` only when `mapped_rows` is confirmed in `available_outputs`.

## Execution Checklist
1. **Check Dictionary**:  
   - If `dictionary_attached` is not in `available_outputs`, execute `load_dictionary`  
   - Verify `dictionary_attached` appears in `available_outputs` after loading

2. **Index Accounts**:  
   - Execute `index_accounts` if `account_index` is missing from `available_outputs`  
   - Confirm `account_index` appears in `available_outputs` after indexing

3. **Map Lines**:  
   - Ensure `source_rows` are accessible from `base_worksheet`  
   - Execute `map_lines` to produce `mapped_rows`  
   - Verify `mapped_rows` appears in `available_outputs` after mapping

4. **Publish**:  
   - Use `publish` when `mapped_rows` is confirmed in `available_outputs`  
   - Ensure no irreversible failures occurred during prior steps

## Cautions
- **Dictionary Dependency**: Loading the dictionary is mandatory before any mapping operations
- **Prerequisite Order**: `index_accounts` must complete before `map_lines`
- **Work Unit Limits**: This workflow requires 3 work units (load_dictionary, index_accounts, map_lines) and 4 calls
- **Outermost Groups**: Ensure `account_expanded` and `period_expanded` are outermost groups before expansion
- **No Redundancy**: This skill does not handle aggregation or store expansion

Current observations and environment feedback always override this skill.