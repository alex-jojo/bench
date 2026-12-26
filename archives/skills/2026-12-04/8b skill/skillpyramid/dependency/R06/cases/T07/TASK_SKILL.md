# Generate Mapped Rows from Source Postings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce `mapped_rows` by ensuring account indexing, dictionary attachment, and group expansions before mapping source postings to reporting lines.

## Possible Strategies
1. Load the account dictionary (`load_dictionary`) to attach metadata.
2. Index source accounts (`index_accounts`) to link them to supplier records.
3. Expand required groups (`expand_store`) to ensure prerequisites for mapping.
4. Map lines (`map_lines`) to assign reporting lines to original postings.
5. Publish the worksheet once `mapped_rows` is confirmed.

## Retrieved Lessons
- **Prerequisite Expansion**: `account_expanded` and `period_expanded` are already available, but `store_expanded` may be required (from `dependency-r06-r10`). 
- **Dictionary and Indexing**: `dictionary_attached` and `account_index` are missing and must be generated before `map_lines` (from `dependency-r06-r10`).
- **Single-Use Constraints**: Expansions and mappings are irreversible once applied (from `direct-group-expansion`).

## Execution Checklist
- **Step 1**: Check if `dictionary_attached` is in `available_outputs`. If not, use `load_dictionary` (costs 1 call, 0 work units).  
- **Step 2**: Verify `account_index` exists. If not, execute `index_accounts` (costs 1 call, 1 work unit).  
- **Step 3**: Confirm `store_expanded` is available. If missing, apply `expand_store` (costs 1 call, 1 work unit).  
- **Step 4**: Execute `map_lines` to generate `mapped_rows` (costs 1 call, 1 work unit).  
- **Step 5**: Inspect `available_outputs` to confirm `mapped_rows` is present. If yes, use `publish` to submit (costs 1 call, 0 work units).  

## Cautions
- **Work Unit Limits**: Only 4 work units are available; avoid unnecessary steps.  
- **Prerequisite Order**: `load_dictionary` and `index_accounts` must precede `map_lines`.  
- **Expansion Irreversibility**: `expand_store` cannot be reapplied once `store_expanded` is available.  
- **Call Efficiency**: Use exactly 4 calls (load_dictionary, index_accounts, expand_store, map_lines, publish) to stay within `remaining_calls` (6).  

Current observations and environment feedback always override this skill.