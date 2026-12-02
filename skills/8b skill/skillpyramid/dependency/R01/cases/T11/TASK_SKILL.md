# Source Posting Expansion and Publication

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate source postings with period, store, source account, and signed amount data by expanding necessary groups and publishing when the worksheet meets the source_rows requirements.

## Possible Strategies
1. Load the account dictionary to enable mapping operations
2. Expand store and account groups to unlock detailed reporting
3. Publish the worksheet once all required expansions are complete

## Retrieved Lessons
- **Dependency-r01-r20**: Loading the dictionary and expanding store/account groups directly enables source_rows publication
- **Expand-group-publish**: Reusable pattern for expanding groups (period, store, account) and immediate publication
- **Dependency-r01-r02**: Store expansion alone can satisfy certain deliverables, but account expansion is required for full source_rows

## Execution Checklist
1. **Load Dictionary**: Use `load_dictionary` to attach the account dictionary (required prerequisite for mapping)
2. **Expand Store**: Apply `expand_store` to materialize store group details
3. **Expand Account**: Apply `expand_account` to materialize account group details
4. **Publish**: Submit the worksheet once all required expansions are complete

## Cautions
- Limited to 4 calls and 2 work units: 
  - `load_dictionary` (1 call, 1 work unit)
  - `expand_store` (1 call, 1 work unit)
  - `expand_account` (1 call, 1 work unit)
  - `publish` (1 call, 0 work units)
- Must avoid redundant expansions of already present groups
- Requires proper group expansion before any mapping operations
- Verify `store_expanded` and `account_expanded` are in `available_outputs` before publishing

Current observations and environment feedback always override this skill.