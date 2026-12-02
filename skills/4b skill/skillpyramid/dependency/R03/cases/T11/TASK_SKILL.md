# Source Posting Processor

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Prepare a worksheet to deliver original postings with period, store, source account, and signed amount details by expanding store groups and mapping lines.

## Possible Strategies
1. Expand the store group to access period and store details.
2. Map lines to assign reporting lines to original postings.
3. Verify that `source_rows` contains the required fields before publication.

## Retrieved Lessons
- **workflow-driven-worksheet-preparation**: Apply sequential tool application (expand_store → map_lines) to materialize required outputs.
- **dependency-r03-r08**: Expanding store, account, and period groups is necessary to generate required outputs.
- **dependency-r03-r10**: Mapping lines after indexing accounts is sufficient to produce `mapped_rows`, which may align with `source_rows`.

## Execution Checklist
1. **Expand Store Group**: Use `expand_store` to access period and store details.
2. **Map Lines**: Apply `map_lines` to assign reporting lines to original postings.
3. **Verify Output**: Use `inspect` to confirm `source_rows` contains period, store, source account, and signed amount.
4. **Publish**: Submit the worksheet when `source_rows` meets the target criteria.

## Cautions
- Avoid reapplying operations already performed by the supplier.
- Ensure `store_expanded` is available before expanding periods or accounts.
- If `source_rows` are missing, confirm they are present in the `base_worksheet` or generate them via mapping.
- Single-use processing prevents reapplying tools already performed.

Current observations and environment feedback always override this skill.