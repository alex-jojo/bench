# Create Account Index from Base Worksheet

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate the `account_index` output by loading the account dictionary and indexing source accounts from the base worksheet, fulfilling the requirement to link source account codes to supplier record keys.

## Possible Strategies
1. Load the account dictionary to enable account indexing.  
2. Use the base worksheet data to create the `account_index` output.  
3. Verify `account_index` is available before publishing.  

## Retrieved Lessons
- **load-dictionary-and-index-accounts**: Dictionary loading is foundational for indexing; use `load_dictionary` first.  
- **dependency-r02-r04**: Directly generate `account_index` after ensuring `dictionary_attached` is available.  
- **sequential-account-expansion**: Avoid redundant expansions; focus on core indexing steps.  

## Execution Checklist
1. **Confirm base_worksheet is available** (already in starting_stock).  
2. **Load Dictionary**: Apply `load_dictionary` to attach the account dictionary.  
3. **Index Accounts**: Use `index_accounts` to create `account_index` from the base worksheet.  
4. **Verify Outputs**: Check `available_outputs` includes `account_index` after execution.  
5. **Publish**: Use `publish` to submit the worksheet with `account_index` as the deliverable.  

## Cautions
- Requires `base_worksheet` to contain unprocessed source account data.  
- Fails if `load_dictionary` or `index_accounts` are already applied (redundant operations void the candidate).  
- Limited work units (2) restrict expansion steps; prioritize core indexing.  
- Ensure no other outputs (e.g., `source_rows`, `store_expanded`) are generated unless required.  

Current observations and environment feedback always override this skill.