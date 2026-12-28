# Reporting-Line Assignment Flow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
A structured workflow to assign reporting lines to source accounts, generating the required `mapped_rows` output through sequential tool application.

## Possible Strategies
1. **Load Account Dictionary**: Attach the account dictionary to the workbook using `load_dictionary`.  
2. **Expand Account Group**: Open the account group with `expand_account` to materialize group-level data.  
3. **Index Accounts**: Use `index_accounts` to build a batch index for source account mapping.  
4. **Map Lines**: Apply `map_lines` to assign reporting lines to original postings.  
5. **Publish**: Submit the worksheet when `mapped_rows` is generated and meets deliverable criteria.  

## Retrieved Lessons
- **deliverable-materialization-pattern**: Emphasizes sequential tool use (expand, index, map, publish) for structured deliverables.  
- **dependency-r10-r05**: Confirms that `index_accounts`, `expand_account`, and `map_lines` reliably produce `mapped_rows` when prerequisites are met.  
- **grouped-process-flow-for-deliverable-materialization**: Validates the order of group expansion, indexing, and line mapping as critical for deliverable success.  

## Execution Checklist
1. **Load Dictionary**: Use `load_dictionary` to attach the account dictionary (prerequisite for `index_accounts`).  
2. **Expand Account**: Apply `expand_account` to open the account group (required for `index_accounts`).  
3. **Index Accounts**: Run `index_accounts` to generate `account_index` (necessary for `map_lines`).  
4. **Map Lines**: Execute `map_lines` to assign reporting lines to source accounts, producing `mapped_rows`.  
5. **Publish**: Use `publish` only when `mapped_rows` is present and the worksheet meets the target criteria.  

## Cautions
- **Avoid Reapplying Operations**: Do not re-run `load_dictionary`, `expand_account`, or `index_accounts` if they’ve already been performed by the supplier.  
- **Verify Prerequisites**: Ensure `dictionary_attached` and `account_expanded` are available before proceeding to `index_accounts`.  
- **Single-Use Processing**: Once a tool (e.g., `map_lines`) is applied, it cannot be re-used.  
- **Publication Condition**: `publish` is valid only when `mapped_rows` is fully generated and meets the target deliverable.  

Current observations and environment feedback always override this skill.