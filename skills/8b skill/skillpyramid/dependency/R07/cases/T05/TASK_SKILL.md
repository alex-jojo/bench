# Reporting-Line Assignment for Source Accounts

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign reporting lines to source accounts by leveraging dictionary attachment, account indexing, and mapping workflows to produce `mapped_rows`.

## Possible Strategies
1. **Attach Dictionary First**: Use `load_dictionary` to ensure the account dictionary is available for indexing.
2. **Expand Account Group**: Unlock `source_rows` by expanding the account group (`expand_account`).
3. **Build Account Index**: Use `index_accounts` to create a mapping between source accounts and supplier records.
4. **Map Lines**: Apply `map_lines` to assign reporting lines to each original posting.
5. **Publish Output**: Submit the worksheet once `mapped_rows` is generated.

## Retrieved Lessons
- **Dictionary Attachment**: `load_dictionary` is mandatory before `index_accounts` (dependency-r07-r06).
- **Account Expansion**: `expand_account` unlocks `source_rows` required for mapping (dependency-r07-r02).
- **Indexing Prerequisites**: `index_accounts` depends on expanded groups and the attached dictionary (dependency-r07-r19).
- **Mapping Workflow**: `map_lines` produces `mapped_rows` directly from `source_rows` (dependency-r07-r06).

## Execution Checklist
1. **Check Dictionary Status**:  
   - Use `inspect` to confirm `dictionary_attached` is available.  
   - If missing, execute `load_dictionary` (cost: 1 call, 1 work unit).  

2. **Expand Account Group**:  
   - Execute `expand_account` to unlock `source_rows` (cost: 1 call, 1 work unit).  
   - Verify `account_expanded` appears in `available_outputs` via `inspect`.  

3. **Build Account Index**:  
   - Execute `index_accounts` to create the batch index (cost: 1 call, 1 work unit).  
   - Confirm `account_index` is generated via `inspect`.  

4. **Map Source Rows**:  
   - Execute `map_lines` to assign reporting lines (cost: 1 call, 1 work unit).  
   - Validate `mapped_rows` is produced via `inspect`.  

5. **Publish Final Output**:  
   - Use `publish` to submit the worksheet (cost: 1 call, 0 work units).  
   - Ensure `mapped_rows` is the only required output and no prerequisites are missing.  

## Cautions
- **Work Unit Limits**: Monitor remaining work units (5 available). Avoid unnecessary steps to prevent resource exhaustion.  
- **Prerequisite Checks**: Fail fast if `dictionary_attached` or `source_rows` are missing before `map_lines`.  
- **Redundant Expansions**: Skip `expand_period` or `expand_store` unless explicitly required by the deliverable.  
- **Publication Validation**: Confirm `mapped_rows` is the sole output before publishing to avoid rejection.  

Current observations and environment feedback always override this skill.