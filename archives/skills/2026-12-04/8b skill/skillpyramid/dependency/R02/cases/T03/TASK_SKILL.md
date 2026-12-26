# Reporting-Line Assignment Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `mapped_rows` by indexing accounts, expanding the account group, mapping lines to reporting structure, and publishing the deliverable.

## Possible Strategies
1. Load account dictionary to enable mapping
2. Index source accounts to link to supplier records
3. Expand account group for structured mapping
4. Assign reporting lines to original postings
5. Publish final output

## Retrieved Lessons
- **dictionary_attached** is required before mapping operations
- **source_rows** must be available before invoking `map_lines`
- Avoid unnecessary expansions (period/store) if not required
- Use `expand-group-to-expanded-output` for account expansion

## Execution Checklist
1. **Verify Dictionary**: Check if `dictionary_attached` is available (from `load_dictionary`); if not, attach it first
2. **Index Accounts**: Execute `index_accounts` to create `account_index` linking source accounts to supplier keys
3. **Expand Account**: Use `expand_account` to generate `account_expanded` structure
4. **Map Lines**: Apply `map_lines` to assign reporting lines to source postings, producing `mapped_rows`
5. **Publish**: Call `publish` to submit worksheet with `mapped_rows` as deliverable

## Cautions
- **Work Unit Limit**: 6 units available for processing (4 steps: load_dict, index, expand, map)
- **Call Limit**: 8 calls available (5 steps: load_dict, index, expand, map, publish)
- **Prerequisite Check**: Ensure `source_rows` are available from base worksheet before mapping
- **No Period/Store Expansion**: This workflow excludes unnecessary group expansions
- **Irreversible Failure**: Missing prerequisites (dictionary, source_rows) will void the candidate

Current observations and environment feedback always override this skill.