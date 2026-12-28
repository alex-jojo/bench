# Generate Store Totals

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate store totals per period and reporting line by expanding period groups, mapping lines to source postings, and aggregating data.

## Possible Strategies
1. **Expand the period group** to access period-level data using `expand_period`.
2. **Map lines** to assign reporting lines to source postings using `map_lines`.
3. **Aggregate** the data by period and store using `aggregate` to produce `store_totals`.
4. **Publish** the final result when all deliverables are met.

## Retrieved Lessons
- **tool-driven-output-generation**: Apply tools in sequence to generate required outputs (e.g., `period_expanded`, `mapped_rows`, `store_totals`).
- **dependency-r03-r09**: Load the dictionary when `base_worksheet` and `store_expanded` are available, but this is only required if the dictionary is needed for mapping or aggregation.
- **dependency-r03-r20**: Ensure all required outputs (e.g., `source_rows`, `period_expanded`) are present before publication.

## Execution Checklist
1. **Expand the period group** using `expand_period` to unlock period-level data.
2. **Map lines** to assign reporting lines using `map_lines`, ensuring `source_rows` are properly linked.
3. **Aggregate** the data by period and store using `aggregate` to produce `store_totals`.
4. **Inspect** the worksheet to confirm `store_totals` meets deliverable criteria.
5. **Publish** when all required outputs are present and no irreparable failures occurred.

## Cautions
- Avoid reapplying already performed operations (e.g., `expand_period` if already used).
- Ensure `period_expanded` is available before mapping lines.
- Check that `store_expanded` is already present in starting stock to avoid redundant expansions.
- If `dictionary_attached` is missing, use `load_dictionary` only if required by the task (not explicitly needed here).
- Publication is final and ends the order; verify all outputs are correct before submitting.