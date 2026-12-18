# Year-End Adjustment Mapping Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Map original postings to reporting lines using pre-attached dictionaries and existing indices, preserving year-end adjustment entries with signed amounts.

## Possible Strategies
1. Verify `account_index` and `dictionary_attached` are available from starting stock
2. Execute `map_lines` to generate `mapped_rows` with reporting lines
3. Validate `mapped_rows` contains all original postings with correct signed amounts
4. Publish the worksheet when requirements are met

## Retrieved Lessons
- **Direct Index Generation**: Use `index_accounts` only if dictionary is not pre-attached (not needed here)
- **Mapping Workflow**: Requires `map_lines` after ensuring `account_index` and `dictionary_attached` are present
- **Preservation Rule**: Must maintain separate entries with equal signed amounts through mapping

## Execution Checklist
- [ ] Confirm `account_index` and `dictionary_attached` are in available_outputs
- [ ] Execute `map_lines` to produce `mapped_rows`
- [ ] Inspect worksheet to verify `mapped_rows` contains all original postings
- [ ] Check signed amounts match year-end adjustment requirements
- [ ] Publish when worksheet meets deliverable criteria

## Cautions
- Do not expand unnecessary groups (consumes work units)
- Ensure mapping preserves individual postings without aggregation
- Monitor remaining calls (5 available) and work units (3 available)
- Verify `mapped_rows` contains all source rows before publication

Current observations and environment feedback always override this skill.