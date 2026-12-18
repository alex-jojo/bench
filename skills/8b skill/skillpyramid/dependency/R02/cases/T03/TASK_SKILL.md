# Map Original Postings to Reporting Lines

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign reporting lines to original postings using the account dictionary and index, ensuring prerequisite data is prepared before mapping.

## Possible Strategies
1. Load the account dictionary and build the batch index to enable mapping.
2. Expand the account group to unlock source rows if required.
3. Map original postings to reporting lines using `map_lines`.
4. Validate completion and publish the `mapped_rows` output.

## Retrieved Lessons
- **dependency-r02-r05**: Use `load_dictionary` and `index_accounts` for foundational data preparation. Expand `account` if `source_rows` are missing.
- **dependency-r02-r06**: Sequentially apply `map_lines` after ensuring `dictionary_attached` and `account_index` are available.
- **dependency-r02-r17**: Map lines to generate `mapped_rows` as the deliverable, bypassing aggregation steps.

## Execution Checklist
1. **Check Prerequisites**:  
   - Confirm `dictionary_attached` and `account_index` are not already present (failure if they exist).  
   - Verify `starting_stock` includes the supplier's batch.  

2. **Load Dictionary and Index**:  
   - Apply `load_dictionary` to attach the account dictionary.  
   - Apply `index_accounts` to build the batch index linking source accounts to supplier records.  

3. **Unlock Source Rows**:  
   - If `source_rows` are not in `available_outputs`, apply `expand_account` to open the account group.  

4. **Map Postings**:  
   - Apply `map_lines` to assign reporting lines to original postings, producing `mapped_rows`.  

5. **Finalize Delivery**:  
   - Use `inspect` to confirm `mapped_rows` is in `available_outputs`.  
   - Apply `publish` to submit the worksheet for delivery.  

## Cautions
- **Redundant Operations**: Avoid reapplying `load_dictionary` or `index_accounts` if `dictionary_attached` or `account_index` already exist.  
- **Missing Source Rows**: If `source_rows` are absent after expanding the account group, the mapping step fails irreversibly.  
- **Resource Limits**: Ensure remaining calls and work units are sufficient for all steps (max 8 calls, 6 work units).  

Current observations and environment feedback always override this skill.