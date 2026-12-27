# Hierarchical Financial Aggregation for Period-Store

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Aggregate financial data across periods, stores, and reporting lines to produce store_totals with correct groupings.

## Possible Strategies
1. Expand exposed period and store groups to materialize period_expanded and store_expanded.
2. Load the account dictionary to enable mapping of source rows to reporting lines.
3. Map source rows to reporting lines using the dictionary.
4. Aggregate data by period, store, and reporting line to generate store_totals.
5. Publish the worksheet once all required outputs are materialized.

## Retrieved Lessons
- **Hierarchical-grouping-and-dictionary-processing-for-publication**: Expand period, store, and account groups in sequence to enable publication.
- **Dependency-r01-r08**: Expanding period and store groups directly supports the publication of store_totals.
- **Dependency-r01-r03**: Group expansions (period, store, account) are sufficient to meet deliverable criteria without intermediate mapping.

## Execution Checklist
1. **Expand period group**: Use `expand_period` to generate `period_expanded`.
2. **Expand store group**: Use `expand_store` to generate `store_expanded`.
3. **Load account dictionary**: Use `load_dictionary` to attach the account dictionary (`dictionary_attached`).
4. **Map source rows**: Use `map_lines` to assign reporting lines to source rows (`mapped_rows`).
5. **Aggregate data**: Use `aggregate` to produce `store_totals` by grouping on period, store, and reporting line.
6. **Publish**: Use `publish` to submit the worksheet for delivery once `store_totals` is generated.

## Cautions
- Avoid reapplying already-executed operations (e.g., `expand_period` after it's been used).
- Ensure `dictionary_attached` is loaded before `map_lines` to prevent invalid mappings.
- Prioritize expanding period and store groups before account groups to align with the required output.
- If `store_totals` is not generated after aggregation, verify that grouping keys (period, store, reporting line) are correctly specified.
- The single-use rule applies to all operations; reusing an operation voids the candidate.

Current observations and environment feedback always override this skill.