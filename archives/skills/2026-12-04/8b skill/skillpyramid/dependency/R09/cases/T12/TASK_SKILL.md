# Year-End Mapping Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce `mapped_rows` by expanding the account group and mapping source postings to reporting lines, preserving year-end adjustment entries.

## Possible Strategies
1. Confirm `dictionary_attached` is available via `inspect` (already in starting_stock)
2. Expand the account group using `expand_account` to produce `account_expanded`
3. Execute `map_lines` to assign reporting lines to source postings
4. Validate `mapped_rows` meets delivery requirements via `inspect`
5. Submit worksheet using `publish` when ready

## Retrieved Lessons
- Use `expand_account` for account group expansion (avoids redundant expansions)
- Ensure `account_expanded` is created before mapping operations
- Leverage existing `dictionary_attached` from starting_stock
- Preserve entries with equal signed amounts through direct mapping

## Execution Checklist
- [ ] Inspect worksheet to confirm `dictionary_attached` is present (starting_stock)
- [ ] Use `expand_account` to generate `account_expanded` (missing from initially_missing_outputs)
- [ ] Execute `map_lines` to create `mapped_rows` (required_output)
- [ ] Verify `mapped_rows` contains all year-end adjustment entries with proper sign preservation
- [ ] Publish worksheet using `publish` tool when all requirements are met

## Cautions
- Do not perform redundant expansions if `account_expanded` already exists
- Ensure `account_expanded` is created before mapping operations
- Monitor remaining calls (5 available) and work units (3 available) for critical operations
- Preserve original postings' signed amounts during mapping

Current observations and environment feedback always override this skill.