# Map Reporting Lines from Source

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `mapped_rows` by expanding required groups, loading the account dictionary, indexing accounts, and mapping source postings to reporting lines for financial reporting.

## Possible Strategies
1. Confirm `base_worksheet` and `store_expanded` are available from starting_stock
2. Expand `account_expanded` using `expand-group-and-publish` if missing
3. Load account dictionary with `load_dictionary` to enable mapping
4. Create `account_index` via `index_accounts` for line assignment
5. Execute `map_lines` to produce `mapped_rows`
6. Validate outputs before final publication

## Retrieved Lessons
- **Expand-group-and-publish**: Use atomic group expansion for `account_expanded` when needed
- **Dependency-r10-r05**: Index accounts after group expansion for proper mapping
- **Map-lines-and-aggregate**: Map lines requires complete group expansion and dictionary attachment

## Execution Checklist
- [ ] Inspect available_outputs to confirm `base_worksheet` and `store_expanded` are present
- [ ] If `account_expanded` is missing: 
  - Use `expand_account` to create `account_expanded`
  - Immediately publish after expansion (single-use operation)
- [ ] Load dictionary with `load_dictionary` to attach account dictionary
- [ ] Execute `index_accounts` to build `account_index` linking source accounts to supplier keys
- [ ] Run `map_lines` to assign reporting lines to original postings (requires `account_index` and expanded groups)
- [ ] Inspect `available_outputs` to confirm `mapped_rows` is generated
- [ ] Publish worksheet when `mapped_rows` is complete and all prerequisites are met

## Cautions
- Missing `account_expanded` or `dictionary_attached` will void mapping operations
- `publish` ends the order immediately - ensure all required outputs are available
- Cannot reuse expanded groups from other workflows - expansions must be atomic
- Work units and call limits are finite - optimize step order to avoid failures
- Store expansion (`store_expanded`) is already provided in starting_stock

Current observations and environment feedback always override this skill.