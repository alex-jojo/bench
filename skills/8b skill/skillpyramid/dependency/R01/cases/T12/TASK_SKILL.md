# Year-End Adjustment Mapping Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate mapped_rows for year-end adjustments by expanding required groups, attaching the dictionary, and mapping source rows to reporting lines while preserving batch entries with equal signed amounts.

## Possible Strategies
1. Expand missing groups (account/store) using expand-group pattern
2. Verify dictionary attachment (already in starting_stock)
3. Execute map_lines with account_index and expanded groups
4. Publish when mapped_rows meets preservation requirements

## Retrieved Lessons
- **Dictionary Dependency**: Requires successful load_dictionary before expansion (already in starting_stock)
- **Group Expansion Sequence**: Must expand account and store groups before mapping (initially_missing_outputs confirms need)
- **Preservation Rule**: Mapped_rows must retain original postings with equal signed amounts through mapping process

## Execution Checklist
- [ ] Inspect available_outputs to confirm dictionary_attached (already in starting_stock)
- [ ] Execute expand_account to produce account_expanded (initially_missing_outputs requires this)
- [ ] Verify account_expanded appears in available_outputs via inspect
- [ ] Execute expand_store to produce store_expanded (initially_missing_outputs requires this)
- [ ] Verify store_expanded appears in available_outputs via inspect
- [ ] Execute map_lines using account_index and expanded groups to produce mapped_rows
- [ ] Inspect available_outputs to confirm mapped_rows contains all original postings with equal signed amounts
- [ ] Publish when mapped_rows meets delivery requirements (5 calls remaining)

## Cautions
- Limited to 5 calls and 3 work units: avoid redundant expansions
- Preserve batch entries: ensure mapped_rows retains original postings with equal signed amounts
- No pre-existing store_expanded or account_expanded in starting_stock (confirmed by initially_missing_outputs)
- Work units will decrease with each processing step (3 → 2 → 1 after expansions and mapping)

Current observations and environment feedback always override this skill.