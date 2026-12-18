# Reporting-Line Assignment Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `mapped_rows` by expanding required groups, loading the account dictionary, and mapping source rows to reporting lines for financial reporting deliverables.

## Possible Strategies
1. Load the account dictionary to enable mapping
2. Expand account and store groups to unlock key outputs
3. Index accounts to link source accounts to supplier keys
4. Map lines to assign reporting lines to original postings
5. Validate output completeness before publication

## Retrieved Lessons
- **Dictionary Attachment**: Must be performed before mapping (from dependency-r08-r05)
- **Group Expansion Order**: Account and store groups must be expanded before mapping (from dependency-r08-r06)
- **Prerequisite Validation**: Ensure `account_expanded` and `store_expanded` are available before indexing (from dependency-r08-r17)
- **Single-Use Constraint**: Reusing group expansions voids the candidate (from dependency-r08-r05)

## Execution Checklist
1. **Load Dictionary** (`load_dictionary`): 
   - Confirms `dictionary_attached` is available in `available_outputs`
   - Costs 1 work unit

2. **Expand Account Group** (`expand_account`): 
   - Confirms no prior account expansion
   - Produces `account_expanded` for indexing
   - Costs 1 work unit

3. **Index Accounts** (`index_accounts`): 
   - Requires `account_expanded` in `available_outputs`
   - Produces `account_index` for mapping
   - Costs 1 work unit

4. **Expand Store Group** (`expand_store`): 
   - Confirms no prior store expansion
   - Produces `store_expanded` for mapping context
   - Costs 1 work unit

5. **Map Lines** (`map_lines`): 
   - Requires `account_index` and `dictionary_attached`
   - Produces `mapped_rows` deliverable
   - Costs 1 work unit

6. **Publish** (`publish`): 
   - Confirms `mapped_rows` is available in `available_outputs`
   - Ends the order upon successful submission
   - Costs 0 work units

## Cautions
- **Period Expansion**: `period_expanded` is already in starting_stock; no additional expansion needed
- **Work Unit Limit**: Total of 5 work units will be consumed by the first 5 steps
- **Prerequisite Order**: Account expansion must precede indexing; store expansion is optional but recommended
- **Void Risk**: Any failed step (e.g., missing `account_expanded`) permanently voids the candidate
- **Single-Use Groups**: Re-expanding account/store groups after initial use voids the candidate

Current observations and environment feedback always override this skill.