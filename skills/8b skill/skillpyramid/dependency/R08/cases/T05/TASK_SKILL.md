# Reporting-Line Assignment with Group Expansion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign reporting lines to original postings by expanding necessary groups, loading the account dictionary, and mapping lines to produce `mapped_rows` for delivery.

## Possible Strategies
1. **Expand Store Group**: Use `expand_store` to unlock `source_rows` required for account indexing.
2. **Load Dictionary**: Attach the account dictionary to enable mapping between source accounts and reporting lines.
3. **Index Accounts**: Generate `account_index` to link source data to reporting lines.
4. **Map Lines**: Assign reporting lines to original postings using `map_lines`.
5. **Publish**: Submit the worksheet with `mapped_rows` once all prerequisites are met.

## Retrieved Lessons
- **Expand Store First**: Expanding the store group (`expand_store`) unlocks `source_rows` needed for `index_accounts` (from `dependency-r08-r09`).
- **Dictionary Attachment**: `load_dictionary` is critical for mapping operations (from `dependency-r08-r10`).
- **Prerequisite Order**: Ensure `store_expanded` is available before indexing accounts (from `dependency-r08-r07`).
- **Outermost Group Check**: Always verify the group is outermost before expansion (from `expand-group`).

## Execution Checklist
- **Check Store Expansion**: Confirm `store_expanded` is not already in `available_outputs`. If missing, expand the store group using `expand_store`.
- **Load Dictionary**: Execute `load_dictionary` to attach the account dictionary.
- **Index Accounts**: Apply `index_accounts` to generate `account_index` using `source_rows` unlocked by `store_expanded`.
- **Map Lines**: Run `map_lines` to assign reporting lines to original postings, producing `mapped_rows`.
- **Publish**: Use `publish` once `mapped_rows` is generated and all prerequisites are satisfied.

## Cautions
- **Group Validity**: Expanding a non-outermost group voids the candidate. Always verify the store group is outermost.
- **Prerequisite Checks**: Ensure `store_expanded` is missing from `available_outputs` before expanding. If present, skip expansion.
- **Resource Limits**: Monitor remaining calls and work units to avoid exceeding limits during expansion or mapping.
- **No Redundancy**: This workflow does not handle aggregation; it focuses on mapping and publication.

Current observations and environment feedback always override this skill.