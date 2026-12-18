# Reporting-Line Assignment with Group Expansion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `mapped_rows` by expanding required groups (account, period, store), loading the account dictionary, and applying mapping logic to source_rows.

## Possible Strategies
1. **Group Expansion**: Use `expand_account` to unlock account-level data (required for mapping). 
2. **Dictionary Loading**: Attach the account dictionary via `load_dictionary` to link accounts to supplier records. 
3. **Mapping**: Apply `map_lines` to assign reporting lines to original postings using expanded groups and dictionary data. 
4. **Publication**: Submit `mapped_rows` as the deliverable once all prerequisites are satisfied.

## Retrieved Lessons
- **Group Expansion**: `expand_account` is mandatory for account-level mapping (from `dependency-r09-r17` and `dependency-r09-r10`). 
- **Dictionary Dependency**: `load_dictionary` is required to establish account-supplier links (from `dependency-r09-r06`). 
- **Single-Use Constraints**: Reusing `map_lines` or other tools after success voids the candidate (from `dependency-r09-r05`). 

## Execution Checklist
1. **Verify Prerequisites**: Confirm `store_expanded` is available from `starting_stock`. 
2. **Expand Account Group**: Apply `expand_account` to produce `account_expanded`. 
3. **Load Dictionary**: Use `load_dictionary` to create `dictionary_attached`. 
4. **Map Lines**: Execute `map_lines` to generate `mapped_rows` from source_rows. 
5. **Publish**: Submit `mapped_rows` via `publish` when all prerequisites are met. 

## Cautions
- **Group Order**: Expand `account` group before mapping to ensure data availability. 
- **Dictionary Attachment**: Skip `load_dictionary` only if `dictionary_attached` is already present. 
- **Work Unit Limits**: Monitor `work_units` and `remaining_calls` to avoid exceeding resource limits. 
- **Irreversible Failure**: Omitting `expand_account` or `load_dictionary` will invalidate the workflow. 

Current observations and environment feedback always override this skill.