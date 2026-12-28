# Reporting Line Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign reporting lines to source accounts using the `map_lines` tool after initializing account hierarchies and loading dictionaries.

## Possible Strategies
1. **Expand Account Group**: Use `expand_account` to materialize account metadata.
2. **Load Dictionary**: Attach the account dictionary with `load_dictionary`.
3. **Index Accounts**: Build a batch index with `index_accounts`.
4. **Map Lines**: Apply `map_lines` to assign reporting lines to source postings.
5. **Publish**: Submit the worksheet for delivery once `mapped_rows` are generated.

## Retrieved Lessons
- **Group Hierarchy Initialization**: Expand period, store, and account groups to enable downstream tools (e.g., `map_lines`).  
- **Dependency-r02-r05**: `map_lines` requires `account_expanded` and `account_index` for successful mapping.  
- **Dependency-r02-r10**: `map_lines` depends on `period_expanded` and `account_expanded` for valid output.

## Execution Checklist
1. **Expand Account Group**: Run `expand_account` to generate `account_expanded`.  
2. **Load Dictionary**: Execute `load_dictionary` to attach the account dictionary.  
3. **Build Account Index**: Use `index_accounts` to create `account_index`.  
4. **Assign Reporting Lines**: Apply `map_lines` to produce `mapped_rows`.  
5. **Publish Result**: Use `publish` to submit the worksheet when `mapped_rows` are available.  

## Cautions
- Avoid reapplying operations already performed (e.g., `expand_account` after `account_expanded` is generated).  
- Verify `account_expanded` and `account_index` are present before calling `map_lines`.  
- Ensure `period_expanded` (from starting stock) is available for grouping context.  
- Do not skip `load_dictionary` if the account dictionary is required for mapping.  
- Publication is only valid when `mapped_rows` are explicitly generated.  

Current observations and environment feedback always override this skill.