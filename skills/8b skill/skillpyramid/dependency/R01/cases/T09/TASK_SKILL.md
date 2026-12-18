# Source Posting Register

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate source_rows with period, store, source account, and signed amount for each original posting by expanding groups, loading dictionaries, indexing accounts, and mapping lines.

## Possible Strategies
1. Expand account and store groups to access granular data
2. Load account dictionary for code-to-name mapping
3. Index source accounts to link to supplier records
4. Map lines to assign period/store/account fields to original postings
5. Verify all required outputs before publishing

## Retrieved Lessons
- Use expand-group for sequential account/store expansion (from dependency-r01-r20)
- Load dictionary before account indexing (from dependency-r01-r16)
- Map lines after account expansion and indexing (from dependency-r01-r10)
- Ensure all group expansions complete before mapping (from dependency-r01-r07)

## Execution Checklist
1. **Check Account Expansion**:  
   - Use `inspect` to verify `account_expanded` is missing from `available_outputs`  
   - Execute `expand_account` if missing  

2. **Check Store Expansion**:  
   - Use `inspect` to verify `store_expanded` is missing from `available_outputs`  
   - Execute `expand_store` if missing  

3. **Load Dictionary**:  
   - Execute `load_dictionary` if `dictionary_attached` is not in `available_outputs`  

4. **Index Accounts**:  
   - Execute `index_accounts` to build batch index linking accounts to supplier keys  

5. **Map Lines**:  
   - Execute `map_lines` to assign period/store/account fields to original postings  
   - Verify `mapped_rows` appears in `available_outputs` via `inspect`  

6. **Publish**:  
   - Execute `publish` when `mapped_rows` contains period, store, source account, and signed amount for each original posting  

## Cautions
- Ensure account/store expansions complete before mapping (expand-group single-use constraint)
- Verify dictionary attachment before account indexing (load_dictionary prerequisite)
- Monitor work units (3 remaining) and calls (5 remaining) to avoid resource exhaustion
- Confirm `mapped_rows` contains all required fields before final publication
- Do not reapply expand_* tools on already expanded groups

Current observations and environment feedback always override this skill.