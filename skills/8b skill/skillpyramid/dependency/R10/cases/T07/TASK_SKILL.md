# Reporting-Line Assignment for Financial Detail

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `mapped_rows` by expanding the account group, attaching the account dictionary, indexing accounts, and mapping original postings to reporting lines for financial reporting.

## Possible Strategies
1. Expand the account group to produce `account_expanded` using `expand_account`.
2. Load the account dictionary to produce `dictionary_attached` using `load_dictionary`.
3. Index accounts to create `account_index` using `index_accounts`.
4. Map original postings to reporting lines using `map_lines` to produce `mapped_rows`.
5. Publish the worksheet once `mapped_rows` is available.

## Retrieved Lessons
- **Expand account group first**: `account_expanded` is required for `index_accounts` and `map_lines` (from `dependency-r10-r05` and `expand-group`).
- **Dictionary attachment prerequisite**: `load_dictionary` must precede `index_accounts` to ensure account mapping accuracy (from `dependency-r10-r05`).
- **Single-group expansion**: Use `expand_account` directly since `period_expanded` and `store_expanded` are already in starting stock (from `expand-group`).

## Execution Checklist
1. **Expand Account Group**  
   - Action: `expand_account`  
   - Check: Confirm `account_expanded` appears in `available_outputs` via `inspect`.  
   - Cost: 1 call, 1 work unit.  

2. **Load Account Dictionary**  
   - Action: `load_dictionary`  
   - Check: Confirm `dictionary_attached` appears in `available_outputs` via `inspect`.  
   - Cost: 1 call, 1 work unit.  

3. **Index Accounts**  
   - Action: `index_accounts`  
   - Check: Confirm `account_index` appears in `available_outputs` via `inspect`.  
   - Cost: 1 call, 1 work unit.  

4. **Map Lines to Reporting**  
   - Action: `map_lines`  
   - Check: Confirm `mapped_rows` appears in `available_outputs` via `inspect`.  
   - Cost: 1 call, 1 work unit.  

5. **Publish Deliverable**  
   - Action: `publish`  
   - Check: Confirm `mapped_rows` is the only required output and publication succeeds.  
   - Cost: 0 calls, 0 work units.  

## Cautions
- **Irreversible operations**: Reusing `expand_account` or `load_dictionary` after they are applied voids the candidate.  
- **Prerequisite order**: `dictionary_attached` must exist before `index_accounts`; skip `expand_account` if `account_expanded` is already present.  
- **Work unit limits**: With 4 work units, ensure no more than 4 processing steps are used (e.g., skip redundant expansions).  
- **No partial publication**: Only publish when `mapped_rows` is the sole required output.  

Current observations and environment feedback always override this skill.