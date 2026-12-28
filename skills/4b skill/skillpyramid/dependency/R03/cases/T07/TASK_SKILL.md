# Assign Reporting Lines to Source Accounts

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign a reporting line to each source account to generate the required `mapped_rows` output, ensuring dependencies are met and deliverables are validated.

## Possible Strategies
1. **Load the account dictionary** to attach the supplier's account definitions.  
2. **Build the account index** to map source accounts to supplier record keys.  
3. **Assign reporting lines** to source postings using the indexed account data.  
4. **Validate** the output via `inspect` and **publish** when `mapped_rows` is confirmed.  

## Retrieved Lessons
- **tool-driven-output-generation**: Apply tools in sequence (load_dictionary → index_accounts → map_lines) to generate required outputs.  
- **dependency-r03-r20**: Ensure `dictionary_attached` and `account_index` are available before using `map_lines`.  
- **dependency-r03-r01**: `store_expanded` is already available, so no redundant expansion is needed.  

## Execution Checklist
1. **Load the account dictionary** (`load_dictionary`) to produce `dictionary_attached`.  
2. **Build the account index** (`index_accounts`) to produce `account_index`.  
3. **Assign reporting lines** (`map_lines`) to generate `mapped_rows`.  
4. **Inspect** the worksheet to confirm `mapped_rows` is present and meets deliverable criteria.  
5. **Publish** the worksheet when all requirements are satisfied.  

## Cautions
- Avoid re-expanding already-open groups (e.g., `account_expanded` is already available).  
- Ensure `dictionary_attached` and `account_index` are generated before applying `map_lines`.  
- If `map_lines` fails, the order is voided immediately.  
- Use `inspect` to verify outputs before publishing.  

Current observations and environment feedback always override this skill.