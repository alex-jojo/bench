# Reporting-Line Assignment for Mapped Rows

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign reporting lines to original postings to produce the required `mapped_rows` output, ensuring compliance with the deliverable's requirement for detailed metadata (period, store, account, amount) per posting.

## Possible Strategies
1. **Unlock Source Data**: Expand account and store groups to access `source_rows` (initially missing) and ensure grouping keys for mapping.  
2. **Dictionary Attachment**: Load the account dictionary to enable accurate mapping via `index_accounts`.  
3. **Index and Map**: Build the batch index to link source accounts to supplier records, then map lines to postings.  
4. **Publish**: Submit the worksheet once `mapped_rows` is confirmed.

## Retrieved Lessons
- **Dependency-r07-r06**: Use `load_dictionary → index_accounts → map_lines` workflow, validated in trajectory R06 with 4 calls.  
- **Dependency-r07-r02**: Prioritize `expand_account` to unlock `source_rows` (observed in trajectory R20).  
- **Dependency-r07-r19**: Ensure `index_accounts` is completed before `publish` to avoid prerequisite failures.  

## Execution Checklist
1. **Check Initial State**: Confirm `base_worksheet` and `dictionary_attached` are available (initially missing outputs include `source_rows`, requiring group expansions).  
2. **Expand Groups**:  
   - Use `expand_account` to produce `account_expanded` (critical for unlocking `source_rows`).  
   - Use `expand_store` to produce `store_expanded` (required for grouping keys).  
3. **Load Dictionary**: Execute `load_dictionary` to attach the account dictionary (mandatory prerequisite for `index_accounts`).  
4. **Index Accounts**: Run `index_accounts` to build the batch index linking source accounts to supplier records.  
5. **Map Lines**: Apply `map_lines` to assign reporting lines to each original posting, producing `mapped_rows`.  
6. **Verify Output**: Use `inspect` to confirm `mapped_rows` meets deliverable requirements (no aggregation needed).  
7. **Publish**: Submit the worksheet via `publish` once `mapped_rows` is complete.  

## Cautions
- **Prerequisite Checks**: Ensure `source_rows` is accessible after group expansions; skip expansions if `source_rows` is already available.  
- **Work Unit Limits**: Monitor remaining work units (6 available); `map_lines` and `index_accounts` consume units.  
- **Avoid Redundancy**: Do not reuse operations already performed by the supplier (e.g., `expand_account` if already done).  
- **Order Sensitivity**: `load_dictionary` must precede `index_accounts`; `map_lines` requires `source_rows` and `account_index`.  

Current observations and environment feedback always override this skill.