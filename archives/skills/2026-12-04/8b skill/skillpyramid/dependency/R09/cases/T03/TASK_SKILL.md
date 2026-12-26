# Reporting-Line Assignment Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign reporting lines to source accounts by loading the account dictionary, expanding the account group, and mapping original postings to generate `mapped_rows`.

## Possible Strategies
1. Load the account dictionary to establish mapping references
2. Expand the account group to access source account data
3. Map original postings to reporting lines using the dictionary
4. Verify `mapped_rows` completeness before publication

## Retrieved Lessons
- **dependency-r09-r05**: Requires loading the dictionary, expanding the account group, and using `map_lines` to produce `mapped_rows`
- **dependency-r09-r10**: Ensures prerequisite expansions and dictionary attachment before mapping
- **expand-group**: Provides reusable account expansion via `expand_account`

## Execution Checklist
1. **Check Dictionary Attachment**: Confirm `dictionary_attached` is available (from `starting_stock` or via `load_dictionary`)
2. **Expand Account Group**: Use `expand_account` to produce `account_expanded` (required for mapping)
3. **Map Postings**: Execute `map_lines` to assign reporting lines to source accounts, producing `mapped_rows`
4. **Verify Completion**: Use `inspect` to confirm `mapped_rows` is generated and all prerequisites are met
5. **Publish Result**: Execute `publish` when worksheet meets deliverable criteria and resources remain sufficient

## Cautions
- Missing `dictionary_attached` or `account_expanded` will block mapping
- Ensure `inspect` confirms outputs are available before proceeding
- Monitor work units (6 available) and calls (8 remaining) to avoid resource exhaustion
- Do not perform redundant expansions if `account_expanded` is already present

Current observations and environment feedback always override this skill.