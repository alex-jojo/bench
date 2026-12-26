# Reporting-Line Assignment for Financial Deliverables

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce `mapped_rows` by expanding required groups, loading a dictionary, indexing accounts, and mapping original postings to reporting lines.

## Possible Strategies
1. Expand store, period, and account groups sequentially to unlock nested data
2. Load account dictionary for mapping accuracy
3. Build account index to link source accounts to supplier keys
4. Map original postings to reporting lines using `map_lines`
5. Publish final `mapped_rows` output

## Retrieved Lessons
- **Group Expansion Sequence**: Expand store → period → account (dependency-r10-r08) to ensure outermost-first group unlocking
- **Dictionary Requirement**: `load_dictionary` is mandatory for account expansion (dependency-r10-r03)
- **Indexing Prerequisite**: `index_accounts` must precede `map_lines` (dependency-r10-r05)
- **Irreversible Operations**: Once applied, group expansions cannot be reapplied (dependency-r10-r01)

## Execution Checklist
1. **Check Initial State**: Confirm `base_worksheet` and `starting_stock` contents match initial observation
2. **Expand Groups**:
   - Execute `expand_store` to produce `store_expanded`
   - Execute `expand_period` to produce `period_expanded`
   - Execute `expand_account` to produce `account_expanded`
3. **Load Dictionary**: Apply `load_dictionary` to attach account dictionary
4. **Index Accounts**: Run `index_accounts` to create `account_index`
5. **Map Lines**: Use `map_lines` to generate `mapped_rows` from source data
6. **Verify Outputs**:
   - Confirm `account_expanded`, `dictionary_attached`, and `account_index` are in `available_outputs`
   - Ensure `mapped_rows` is produced before publication
7. **Publish**: Submit worksheet with `mapped_rows` using `publish` tool

## Cautions
- **Group Order**: Expansions must follow outermost-first rule (store → period → account)
- **Resource Limits**: 6 work units available - prioritize essential operations
- **Irreversibility**: Reapplying any operation after completion voids the candidate
- **Prerequisite Dependency**: `map_lines` requires both `account_index` and `dictionary_attached`
- **Work Unit Management**: Reserve work units for critical operations - inspection costs 0 units

Current observations and environment feedback always override this skill.