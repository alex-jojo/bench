# Reporting-Line Assignment Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `mapped_rows` by expanding required groups, loading the account dictionary, indexing source accounts, and mapping postings to reporting lines.

## Possible Strategies
1. Expand period and store groups to unlock mapping prerequisites
2. Load the account dictionary to attach metadata
3. Build account index linking source accounts to supplier records
4. Map original postings to reporting lines using the index
5. Validate completion criteria before publishing

## Retrieved Lessons
- **Indexed Accounts Requirement**: `index_accounts` must precede `map_lines` (from dependency-r06-r19)
- **Group Expansion Necessity**: Period and store expansions are critical prerequisites (from dependency-r06-r10)
- **Dictionary Dependency**: `load_dictionary` enables proper account indexing (from dependency-r06-r06)
- **Single-Use Constraints**: Expansions and mappings are irreversible once applied

## Execution Checklist
1. **Verify Base Worksheet**: Confirm `base_worksheet` is available in `starting_stock`
2. **Expand Period Group**: Use `expand_period` to produce `period_expanded` (required for mapping)
3. **Expand Store Group**: Use `expand_store` to produce `store_expanded` (required for mapping)
4. **Load Dictionary**: Apply `load_dictionary` to attach account metadata (`dictionary_attached`)
5. **Index Accounts**: Execute `index_accounts` to create `account_index` linking source accounts
6. **Map Lines**: Run `map_lines` with `account_index` and `dictionary_attached` to produce `mapped_rows`
7. **Validate Output**: Confirm `mapped_rows` appears in `available_outputs` and matches deliverable structure
8. **Publish Results**: Use `publish` to submit worksheet when all requirements are met

## Cautions
- **Prerequisite Order**: Expansions must occur before indexing/mapping
- **Single-Use Constraints**: Reapplying expansions or mappings after output is available voids the candidate
- **Resource Limits**: Monitor remaining calls (max 8) and work units (6)
- **Redundancy Risk**: Avoid unnecessary expansions if groups are already available
- **Publication Finality**: `publish` ends the order permanently

Current observations and environment feedback always override this skill.