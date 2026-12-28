# Reporting-Line Mapping Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign reporting lines to source accounts using dictionary loading, account indexing, and mapping processing to generate `mapped_rows` for publication.

## Possible Strategies
1. Expand account and period groups to materialize required expanded outputs.
2. Load the account dictionary to enable mapping.
3. Index accounts to link to supplier records.
4. Map lines to assign reporting lines.
5. Publish once all required outputs are validated.

## Retrieved Lessons
- **group-expansion-for-publication**: Expand store, account, and period groups to generate required outputs for publication.
- **publication-pipeline-coordination**: Coordinate group expansions, dictionary loading, and mapping in sequence to ensure valid outputs.
- **dependency-r04-r06**: Use `index_accounts`, `load_dictionary`, and `map_lines` followed by `publish` to reliably generate `mapped_rows` when expanded groups are available.

## Execution Checklist
1. **Expand Account Group**: Apply `expand_account` to generate `account_expanded` (required for indexing).
2. **Expand Period Group**: Apply `expand_period` to generate `period_expanded` (required for indexing).
3. **Index Accounts**: Apply `index_accounts` to create `account_index` using `account_expanded`.
4. **Load Dictionary**: Apply `load_dictionary` to attach the account dictionary (`dictionary_attached`).
5. **Map Lines**: Apply `map_lines` to assign reporting lines, producing `mapped_rows`.
6. **Publish**: Submit the worksheet using `publish` once all required outputs are validated.

## Cautions
- **Resource Constraints**: Ensure work units and release candidates are sufficient for all steps. Each operation consumes 1 work unit.
- **Prerequisite Checks**: Missing `account_expanded` or `period_expanded` voids the candidate. Verify their presence before proceeding.
- **Single-Use Operations**: Do not reapply `index_accounts` or `map_lines` after failure.
- **Order Dependency**: Expanding account and period groups must occur before indexing and mapping.

Current observations and environment feedback always override this skill.