# Publication Pipeline Coordination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Coordinate store, account, and period group expansions with data mapping and aggregation to produce store_totals for publication, leveraging starting_stock outputs and available tools.

## Possible Strategies
1. Expand store, account, and period groups in sequence to materialize required expanded outputs.
2. Load the account dictionary to enable mapping and aggregation.
3. Use index_accounts and map_lines to generate mapped_rows.
4. Apply aggregate to produce store_totals.
5. Validate all required outputs before publication.

## Retrieved Lessons
- **Group Expansion Order**: Expand store → account → period for dependent outputs (from `group-expansion-for-publication`).
- **Dictionary Loading**: Load dictionary before mapping (from `publication-preparation-framework`).
- **Single-Use Operations**: Avoid reapplying tools like `index_accounts` or `aggregate` after failure (from `publication-pipeline-coordination`).

## Execution Checklist
1. **Check Expanded Groups**: Ensure `store_expanded` (already present in starting_stock), `account_expanded`, and `period_expanded` are available. If missing, apply `expand_account` and `expand_period`.
2. **Load Dictionary**: Use `load_dictionary` to attach the account dictionary.
3. **Index Accounts**: Apply `index_accounts` to generate `account_index`.
4. **Map Lines**: Use `map_lines` to create `mapped_rows`.
5. **Aggregate**: Run `aggregate` to produce `store_totals`.
6. **Publish**: Submit worksheet with `publish` once all required outputs are present.

## Cautions
- **Prerequisite Checks**: Missing `period_expanded` or `account_expanded` voids the candidate (from `dependency-r04-r18`).
- **Order Sensitivity**: Store expansions must precede account and period expansions for dependent outputs (from `publication-preparation-framework`).
- **Resource Constraints**: Limited work units require precise operation ordering; avoid redundant expansions.
- **Single-Use Tools**: Once applied, tools like `index_accounts` or `aggregate` cannot be reapplied (from `publication-pipeline-coordination`).

Current observations and environment feedback always override this skill.