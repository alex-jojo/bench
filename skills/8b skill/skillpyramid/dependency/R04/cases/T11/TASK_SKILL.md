# Source Posting Register

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate source postings with period, store, source account, and signed amount fields using worksheet expansions, dictionary attachment, and mapping operations.

## Possible Strategies
1. Confirm store expansion is already available from starting stock
2. Expand account and period groups to unlock source rows
3. Attach account dictionary for mapping
4. Map source rows to reporting lines
5. Validate mapped rows contain required fields before publication

## Retrieved Lessons
- **dependency-r04-r08**: Requires expanding store, account, and period groups to unlock source_rows
- **dependency-r04-r10**: Mapping requires account/period expansions, dictionary attachment, and optional store expansion
- **dependency-r04-r05**: Dictionary and period expansion are critical for successful mapping

## Execution Checklist
- [ ] Confirm `store_expanded` is available from starting stock
- [ ] Execute `expand_account` to produce `account_expanded`
- [ ] Execute `expand_period` to produce `period_expanded`
- [ ] Run `load_dictionary` to attach account dictionary
- [ ] Apply `map_lines` to assign reporting lines using expanded groups and dictionary
- [ ] Inspect `available_outputs` to confirm `mapped_rows` contains period, store, source account, and signed amount fields
- [ ] Publish worksheet if `mapped_rows` meets deliverable criteria

## Cautions
- Limited work units (2) require efficient ordering of operations
- Missing dictionary attachment will prevent successful mapping
- Cannot reapply expansions after they've been used
- Verify `mapped_rows` contains all required fields before publication

Current observations and environment feedback always override this skill.