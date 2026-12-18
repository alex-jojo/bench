# Reporting-Line Assignment for Financial Deliverables

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign reporting lines to original postings using the account dictionary and index, producing the required `mapped_rows` output for delivery.

## Possible Strategies
1. Load the account dictionary to attach it to the workbook (`load_dictionary`).  
2. Index source accounts to link them to supplier record keys (`index_accounts`).  
3. Map original postings to reporting lines using the dictionary and index (`map_lines`).  
4. Publish the worksheet once `mapped_rows` is generated.

## Retrieved Lessons
- **dependency-r02-r06**: Use `load_dictionary` and `index_accounts` as foundational steps before mapping.  
- **sequential-account-expansion**: Ensure `period_expanded` and `store_expanded` are already available from starting_stock.  
- **dependency-r02-r15**: Validate `source_rows` exists in `available_outputs` before mapping (assumed via starting_stock).  

## Execution Checklist
- **Check dictionary status**: If `dictionary_attached` is missing, apply `load_dictionary` (1 call, 1 work unit).  
- **Check account index**: If `account_index` is missing, apply `index_accounts` (1 call, 1 work unit).  
- **Map lines**: Apply `map_lines` to generate `mapped_rows` (1 call, 1 work unit).  
- **Publish**: Submit the worksheet for delivery using `publish` (0 calls, 0 work units).  

## Cautions
- Missing `dictionary_attached` or `account_index` prerequisites voids the workflow.  
- Reusing `load_dictionary` or `index_accounts` after initial application ends the order.  
- Ensure `source_rows` exists in `available_outputs` (provided by starting_stock).  
- Total cost: 3 calls and 3 work units (within 6 calls and 4 work units budget).  
Current observations and environment feedback always override this skill.