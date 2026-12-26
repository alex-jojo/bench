# Process Store Totals per Period and Reporting Line

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate signed totals per period, store, and reporting line by expanding grouping contexts, mapping lines, and aggregating data.

## Possible Strategies
1. Expand period and store groups to materialize required grouping keys.
2. Load the account dictionary to enable line mapping.
3. Assign reporting lines to source postings.
4. Aggregate totals by period and store.
5. Validate deliverable and publish results.

## Retrieved Lessons
- **Expand Period/Store**: Required to generate `period_expanded` and `store_expanded` for grouping context.
- **Dictionary Attachment**: Necessary to link source accounts to supplier records before mapping.
- **Mapping → Aggregation**: Critical for assigning reporting lines and generating `store_totals`.
- **Publish**: Only valid when `store_totals` is finalized and all prerequisites are met.

## Execution Checklist
1. **Expand Period**: Apply `expand_period` to generate `period_expanded` (required for grouping).
2. **Expand Store**: Apply `expand_store` to generate `store_expanded` (required for mapping).
3. **Load Dictionary**: Use `load_dictionary` to attach account metadata (prerequisite for mapping).
4. **Map Lines**: Apply `map_lines` to assign reporting lines to source postings.
5. **Aggregate Totals**: Use `aggregate` to produce `store_totals` (required deliverable).
6. **Validate and Publish**: Confirm `store_totals` is present and apply `publish` to submit results.

## Cautions
- **Single-Use Tools**: Reapplying `expand_period`, `expand_store`, or `aggregate` voids the candidate.
- **Missing Prerequisites**: Missing `dictionary_attached` or `store_expanded` invalidates mapping or aggregation.
- **Work Unit Limits**: Ensure steps are executed within allocated work units (7 available).
- **Publication Validity**: `publish` is only valid when `store_totals` meets the "signed per period/store/reporting line" requirement.

Current observations and environment feedback always override this skill.