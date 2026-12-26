# Account Index Production

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the `account_index` output by loading the account dictionary, expanding the store group, and indexing accounts using the dictionary. This ensures the deliverable meets the required format and constraints.

## Possible Strategies
1. Load the account dictionary to enable mapping of source account codes to supplier keys.
2. Expand the store group to access hierarchical data structures required for indexing.
3. Apply the `index_accounts` tool to generate the `account_index` using the dictionary and expanded data.
4. Verify the `account_index` is available before publishing.

## Retrieved Lessons
- **dependency-r04-r14**: Index accounts using the dictionary and ensure store expansion is completed before proceeding.
- **dependency-r04-r08**: Expand store, account, and period groups to unlock source rows (though period expansion is not required here).
- **dependency-r04-r16**: Ensure store expansion is completed before mapping lines, which aligns with the need for structured data prior to indexing.

## Execution Checklist
1. **Check for dictionary attachment**:  
   - If `dictionary_attached` is not in `available_outputs`, execute `load_dictionary`.  
   - This step consumes 1 work unit and 1 call.  

2. **Expand the store group**:  
   - Execute `expand_store` to produce `store_expanded`.  
   - This step consumes 1 work unit and 1 call.  

3. **Index accounts**:  
   - Execute `index_accounts` to generate `account_index` using the dictionary and expanded store data.  
   - This step consumes 1 work unit and 1 call.  

4. **Verify output**:  
   - Use `inspect` to confirm `account_index` is in `available_outputs`.  
   - No work units consumed.  

5. **Publish**:  
   - If `account_index` matches the deliverable criteria, execute `publish` to submit the worksheet.  
   - No work units consumed.  

## Cautions
- **Work unit limits**: Only 2 work units are available, so steps must be optimized to avoid exceeding the limit.  
- **Prerequisite checks**: Ensure `dictionary_attached` is present before `index_accounts` to prevent errors.  
- **Store expansion**: Required for structured data, but must be prioritized to avoid workflow failure.  
- **Single-use processing**: Reapplying any step voids the candidate; ensure each operation is performed only once.  

Current observations and environment feedback always override this skill.