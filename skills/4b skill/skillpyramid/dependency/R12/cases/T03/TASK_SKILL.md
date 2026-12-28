# Assign Reporting Lines to Source Accounts

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign a reporting line to each source account using the account dictionary and mapping tools to generate the required output `mapped_rows`.

## Possible Strategies
1. Load the account dictionary to establish mapping relationships.  
2. Index source accounts to link them to supplier record keys.  
3. Apply `map_lines` to assign reporting lines to original postings.  
4. Validate the output and publish when `mapped_rows` is generated.  

## Retrieved Lessons
- **Load dictionary first**: The account dictionary must be attached before mapping lines can be assigned.  
- **Index accounts**: Building the account index ensures correct linking to supplier records.  
- **Map lines directly**: `map_lines` produces `mapped_rows` when prerequisites (dictionary and index) are satisfied.  
- **Publish on completion**: `publish` is triggered once `mapped_rows` is validated.  

## Execution Checklist
1. **Load dictionary**: Use `load_dictionary` to attach the account dictionary.  
2. **Index accounts**: Execute `index_accounts` to build the batch index.  
3. **Map lines**: Apply `map_lines` to assign reporting lines to source accounts.  
4. **Publish**: Use `publish` to submit the worksheet when `mapped_rows` is validated.  

## Cautions
- Ensure `load_dictionary` is completed before `map_lines` to avoid voiding the candidate.  
- Missing prerequisites (e.g., unattached dictionary or unindexed accounts) permanently void the order.  
- Reuse pre-existing outputs like `source_rows` to minimize processing steps.  
- Do not reapply expansions (`expand_account`, `expand_period`, etc.) if they are already in the starting stock.  

Current observations and environment feedback always override this skill.