# Reporting-Line Assignment for Mapped Rows

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign reporting lines to source accounts to generate the required `mapped_rows` output for financial reporting, using available tools and resources optimally.

## Possible Strategies
1. Expand the store group (`expand_store`) to unlock source_rows data.
2. Load the account dictionary (`load_dictionary`) to attach necessary metadata.
3. Index accounts (`index_accounts`) to link supplier records to source rows.
4. Map lines (`map_lines`) to assign reporting lines using the dictionary and index.
5. Publish (`publish`) the completed `mapped_rows` output once all prerequisites are met.

## Retrieved Lessons
- **Expanded Store Requirement**: `expand_store` is needed to access source_rows (dependency-r06-r05).  
- **Dictionary and Indexing**: `load_dictionary` → `index_accounts` is required before `map_lines` (dependency-r06-r06).  
- **Prerequisite Validation**: Ensure `store_expanded` and `dictionary_attached` are available before mapping (dependency-r06-r05).  
- **Resource Efficiency**: Complete the sequence in 4 calls (minimum) to avoid voiding the candidate (dependency-r06-r06).  

## Execution Checklist
1. **Expand Store**: Use `expand_store` to unlock source_rows (required for mapping).  
   - Check if `store_expanded` is already available in `starting_stock`.  
2. **Load Dictionary**: Execute `load_dictionary` to attach the account dictionary.  
   - Confirm `dictionary_attached` is generated.  
3. **Index Accounts**: Run `index_accounts` to create `account_index` using the dictionary.  
   - Verify `account_index` is available before proceeding.  
4. **Map Lines**: Apply `map_lines` to assign reporting lines to source rows.  
   - Ensure `mapped_rows` is generated as the final output.  
5. **Publish**: Use `publish` to submit the worksheet with `mapped_rows` once all prerequisites are met.  
   - Confirm `mapped_rows` is the sole unmet deliverable.  

## Cautions
- **Prerequisite Failures**: Missing `store_expanded` or `dictionary_attached` will void the candidate.  
- **Call Limits**: Use no more than 4 calls to avoid exceeding `remaining_calls` (6 available).  
- **Work Units**: Monitor `work_units` (4 available) to ensure sufficient resources for all steps.  
- **Order Sensitivity**: Deviating from `expand_store` → `load_dictionary` → `index_accounts` → `map_lines` may fail due to missing dependencies.  

Current observations and environment feedback always override this skill.