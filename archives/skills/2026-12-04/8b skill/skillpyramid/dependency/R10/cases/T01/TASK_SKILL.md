# Account Index Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate the `account_index` output by expanding the account group and applying the `index_accounts` tool, ensuring compliance with the required deliverable.

## Possible Strategies
1. Load the account dictionary to enable account expansion and indexing.
2. Expand the account group to produce `account_expanded`.
3. Use `index_accounts` to build the `account_index` from the expanded group.
4. Publish the worksheet once the `account_index` is available.

## Retrieved Lessons
- **dictionary_attached prerequisite**: The `load_dictionary` tool must be used first to attach the account dictionary, as it is required for account expansion and indexing (from `dependency-r10-r04`).
- **Group expansion sequence**: The `expand_account` tool directly produces `account_expanded`, which is a prerequisite for `index_accounts` (from `dependency-r10-r03` and `expand-group`).
- **Single-step indexing**: The `index_accounts` tool directly generates `account_index` without requiring intermediate mapping steps (from `dependency-r10-r04`).

## Execution Checklist
1. **Load Dictionary**:  
   - Use `load_dictionary` to attach the account dictionary.  
   - Verify `dictionary_attached` appears in `available_outputs`.  

2. **Expand Account Group**:  
   - Apply `expand_account` to generate `account_expanded`.  
   - Confirm `account_expanded` is present in `available_outputs`.  

3. **Build Account Index**:  
   - Execute `index_accounts` to produce `account_index`.  
   - Ensure `account_index` is available in `available_outputs`.  

4. **Publish Output**:  
   - Call `publish` once `account_index` meets the deliverable criteria.  
   - Validate publication succeeds with the correct output.  

## Cautions
- **Irreversible Steps**: Once `load_dictionary` or `expand_account` is applied, reusing them is invalid and voids the candidate.  
- **Prerequisite Dependencies**: `dictionary_attached` must be present before `expand_account` is used.  
- **No Extra Steps**: Avoid unnecessary operations like `map_lines` or `aggregate` as they are unrelated to the target `account_index`.  
- **Call Limit**: This workflow uses 4 calls (load_dictionary, expand_account, index_accounts, publish), matching the allowed `remaining_calls` of 4.  

Current observations and environment feedback always override this skill.