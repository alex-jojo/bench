# Generate Mapped Rows from Base Worksheet

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce `mapped_rows` by mapping source accounts to reporting lines using preloaded `account_index` and `dictionary_attached`, while preserving year-end adjustment entries.

## Possible Strategies
1. Expand period and store groups to unlock required groupings for mapping.
2. Use existing `account_index` and `dictionary_attached` to execute `map_lines`.
3. Publish once `mapped_rows` is confirmed.

## Retrieved Lessons
- **Account Index Prerequisite**: `account_index` (from `index_accounts`) is already available in starting_stock, eliminating the need to rebuild it.
- **Group Expansion**: `period_expanded` and `store_expanded` are required prerequisites for `map_lines` (per dependency-r06-r10), even if not explicitly mentioned in the task.
- **Preservation Rule**: Year-end adjustments must remain separate, necessitating group expansions to maintain their distinct entries.

## Execution Checklist
1. **Verify Prerequisites**: Confirm `account_expanded`, `account_index`, and `dictionary_attached` are in `available_outputs` (already satisfied by starting_stock).  
2. **Expand Groups**:  
   - Execute `expand_period` to produce `period_expanded` (cost: 1 call, 1 work unit).  
   - Execute `expand_store` to produce `store_expanded` (cost: 1 call, 1 work unit).  
3. **Map Lines**:  
   - Apply `map_lines` using `account_index` and `dictionary_attached` to generate `mapped_rows` (cost: 1 call, 1 work unit).  
4. **Publish**:  
   - Use `publish` once `mapped_rows` is confirmed in `available_outputs` (cost: 1 call, 0 work units).  

## Cautions
- **Single-Use Constraints**: Reapplying `expand_period`/`expand_store` after outputs are available will void the candidate.  
- **Prerequisite Dependency**: If `period_expanded` or `store_expanded` are missing, mapping will fail.  
- **Work Unit Limit**: Total of 3 work units (used for expansions + mapping) matches the resource limit.  

Current observations and environment feedback always override this skill.