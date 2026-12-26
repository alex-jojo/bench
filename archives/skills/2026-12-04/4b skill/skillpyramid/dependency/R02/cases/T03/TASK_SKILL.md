# Reporting-Line Mapping Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Perform data mapping to assign reporting lines to source accounts and publish the result as `mapped_rows`.

## Possible Strategies
1. Load the account dictionary to enable mapping logic.
2. Index source accounts to link them to supplier records.
3. Expand the account group to materialize account details.
4. Map lines to original postings using the indexed data.
5. Validate `mapped_rows` is produced before publishing.

## Retrieved Lessons
- **Dictionary Attachment**: `load_dictionary` is required to enable `map_lines` (dependency-r02-r06).
- **Account Indexing**: `index_accounts` must precede `map_lines` to ensure accurate mapping (dependency-r02-r06).
- **Group Expansion**: `expand_account` is necessary to expose account details for mapping (dependency-r02-r10).

## Execution Checklist
1. **Load Dictionary**: Use `load_dictionary` to attach the account dictionary.  
   - Check: `dictionary_attached` must be present before indexing.  
2. **Index Accounts**: Apply `index_accounts` to build the batch index.  
   - Check: `account_index` must be available before expanding accounts.  
3. **Expand Account Group**: Use `expand_account` to open the account group.  
   - Check: `account_expanded` is required for line mapping.  
4. **Map Lines**: Execute `map_lines` to assign reporting lines.  
   - Check: `mapped_rows` must be generated before publication.  
5. **Publish**: Submit the worksheet using `publish` when `mapped_rows` is confirmed.  

## Cautions
- **Tool Reuse**: Do not reapply `load_dictionary`, `index_accounts`, or `map_lines` if already executed.  
- **Prerequisite Checks**: Ensure `dictionary_attached` and `account_index` exist before proceeding.  
- **Resource Limits**: Monitor work units (6 available) and release candidates (1) to avoid overuse.  
- **Order Dependency**: `expand_account` must precede `map_lines` to avoid missing account details.  

Current observations and environment feedback always override this skill.