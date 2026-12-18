# Generate Account Index

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate the `account_index` output by attaching the account dictionary and executing the `index_accounts` tool to map source accounts to supplier record keys.

## Possible Strategies
1. Load the account dictionary using `load_dictionary` to enable mapping operations.
2. Execute `index_accounts` to create the required `account_index` output.
3. Verify the presence of `account_index` before finalizing the deliverable.

## Retrieved Lessons
- **load-dictionary**: Dictionary attachment is a prerequisite for mapping operations. Ensure `dictionary_attached` is present before proceeding.
- **dependency-r12-r01**: Dictionary attachment enables account expansion, which is critical for accurate mapping.
- **dependency-r12-r14**: Avoid redundant indexing by checking for existing `account_index` before generating it.

## Execution Checklist
1. **Check Dictionary Attachment**:  
   - Use `inspect` to verify if `dictionary_attached` is in `available_outputs`.  
   - If missing, call `load_dictionary` to attach the dictionary.  
   - *Constraint*: `load_dictionary` requires `account_index` to be present in `starting_stock` or `available_outputs`.  

2. **Generate Account Index**:  
   - Call `index_accounts` to produce `account_index`.  
   - *Constraint*: This operation consumes 1 work unit and 1 call. Ensure sufficient resources (work_units ≥ 1, remaining_calls ≥ 1).  

3. **Verify Output**:  
   - Use `inspect` to confirm `account_index` appears in `available_outputs`.  
   - *Constraint*: Failure to verify voids the candidate irreversibly.  

4. **Publish Deliverable**:  
   - Call `publish` once `account_index` is confirmed.  
   - *Constraint*: Publication ends the order.  

## Cautions
- **Resource Limits**: With only 2 work units, ensure `load_dictionary` and `index_accounts` do not exceed the limit.  
- **Prerequisite Checks**: If `account_index` already exists in `starting_stock`, skip `load_dictionary` but verify it matches the required format.  
- **Call Limits**: With 4 remaining calls, prioritize critical steps like dictionary attachment and indexing to avoid premature exhaustion.  

Current observations and environment feedback always override this skill.