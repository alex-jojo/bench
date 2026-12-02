# Worksheet Aggregation Strategy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Hierarchical worksheet processing to deliver store totals by period, store, and reporting line with optimal resource usage.

## Possible Strategies
Follow a structured workflow: expand necessary groups to unlock source data, establish prerequisites through indexing and dictionary loading, map source rows to reporting lines, and finally aggregate by the required grouping keys.

## Retrieved Lessons
- **hierarchical-worksheet-preparation**: Emphasizes sequential tool application respecting dependencies (expansions first, then indexing/mapping/aggregation).
- **dependency-r01-r06**: Confirms index/load/map sequence for reporting-line prerequisites.
- **dependency-r01-r08**: Demonstrates group expansion as a prerequisite for source data availability.
- **dependency-r01-r10**: Highlights the need to expand store/account groups before mapping.

## Execution Checklist
1. **Expand groups**: Apply `expand_account`, `expand_period`, and `expand_store` to unlock nested data structures and generate `source_rows`.
2. **Load dictionary**: Use `load_dictionary` to attach the account dictionary to the workbook.
3. **Index accounts**: Apply `index_accounts` to link source accounts to supplier records.
4. **Map lines**: Use `map_lines` to assign reporting lines to source postings, producing `mapped_rows`.
5. **Aggregate**: Apply `aggregate` with grouping keys (period, store, reporting line) to produce `store_totals`.
6. **Publish**: Confirm `store_totals` is available and submit via `publish`.

## Cautions
- Avoid redundant group expansions (e.g., only expand once per group).
- Ensure `map_lines` is executed only after `source_rows` are available.
- Verify `mapped_rows` is produced before attempting aggregation.
- Monitor work unit consumption (7 units available; this sequence uses exactly 7 calls).
- Publication should occur only after `store_totals` is explicitly generated.

Current observations and environment feedback always override this skill.