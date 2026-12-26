# Store Close Schedule Processing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Structured-data-aggregation task to deliver store_totals by expanding groups, mapping source rows to reporting lines, and aggregating results while preserving resource constraints.

## Possible Strategies
Follow the proven sequence from dependency-r12-r07: expand necessary groups first, then map lines, and finally aggregate. Avoid redundant expansions and verify prerequisites before aggregation.

## Retrieved Lessons
- **dependency-r12-r06**: Indexing accounts, loading the dictionary, and mapping lines is a critical sequence for reporting-line assignment.
- **dependency-r12-r07**: Pre-expanded groups (store_expanded, period_expanded) enable direct mapping and aggregation without redundant expansions.
- **dependency-r12-r20**: Expanding store/period groups is essential to unlock source_rows, which are required for mapping and aggregation.

## Execution Checklist
1. **Inspect** available outputs to confirm missing prerequisites (e.g., store_expanded, period_expanded, source_rows).
2. **Expand** store and period groups (expand_store, expand_period) if they are missing, to unlock source_rows.
3. **Index accounts** (index_accounts) to create the account_index, enabling mapping.
4. **Load dictionary** (load_dictionary) to attach the account dictionary, a prerequisite for mapping.
5. **Map lines** (map_lines) to assign reporting lines to postings, producing mapped_rows.
6. **Aggregate** (aggregate) using period, store, and reporting line as grouping keys to produce store_totals.
7. **Publish** once store_totals is available and all resource constraints are satisfied.

## Cautions
- Avoid redundant expansions (e.g., re-expanding already-unlocked groups) to preserve work units.
- Verify that `source_rows` are available before mapping to avoid voiding the candidate.
- Ensure `account_index` and `dictionary_attached` are present before running `map_lines`.
- Publication should occur only when `store_totals` is fully generated and matches the deliverable's requirements.

Current observations and environment feedback always override this skill.