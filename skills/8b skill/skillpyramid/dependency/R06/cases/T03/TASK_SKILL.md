# Reporting-Line Assignment via Dictionary and Indexing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign reporting lines to source accounts and deliver `mapped_rows` as the required output.

## Possible Strategies
1. Expand necessary groups (`expand_account`, `expand_period`, `expand_store`) to access source rows.
2. Load the account dictionary (`load_dictionary`) to attach the dictionary to the workbook.
3. Index accounts (`index_accounts`) to build the batch index linking source accounts to supplier record keys.
4. Map lines (`map_lines`) to assign reporting lines to each original posting.
5. Publish (`publish`) the worksheet once `mapped_rows` is available.

## Retrieved Lessons
- **Dependency-r06-r06**: The sequence `load_dictionary → index_accounts → map_lines` is required to produce `mapped_rows`. This ensures prerequisites like `dictionary_attached` and `account_index` are met before mapping.
- **Dependency-r06-r08**: Expanding `account`, `period`, and `store` groups is necessary to access `source_rows` when they are initially missing. This step unlocks the required data for mapping.
- **Dependency-r06-r19**: Publication must occur only after all required outputs (e.g., `account_index`) are explicitly generated. Premature publication voids the candidate.

## Execution Checklist
1. **Expand Groups**: Use `expand_account`, `expand_period`, and `expand_store` to unlock `source_rows` (required for mapping).  
2. **Load Dictionary**: Execute `load_dictionary` to attach the account dictionary (`dictionary_attached`).  
3. **Index Accounts**: Run `index_accounts` to create `account_index` (prerequisite for `map_lines`).  
4. **Map Lines**: Apply `map_lines` to assign reporting lines, producing `mapped_rows`.  
5. **Publish**: Use `publish` only after `mapped_rows` is confirmed as the sole unmet deliverable.  

## Cautions
- **Group Expansion**: Missing group expansions (e.g., `expand_account`) will prevent access to `source_rows`, invalidating the workflow.  
- **Dictionary Prerequisite**: Omitting `load_dictionary` blocks `index_accounts`, which is critical for mapping.  
- **Work Unit Limits**: The sequence uses 6 work units (1 per tool) and 6 calls, leaving 2 calls for verification or adjustments.  
- **Publication Timing**: Publishing before `mapped_rows` is complete voids the candidate. Verify `mapped_rows` is the only missing output before finalizing.  

Current observations and environment feedback always override this skill.