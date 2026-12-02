# Ledger Close: Period-Specific Store Totals

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate period-specific store totals by expanding data groups, mapping financial lines, and aggregating totals while respecting resource constraints.

## Possible Strategies
1. Expand period and store groups to materialize required data structures.
2. Map financial lines using available source data (base_worksheet).
3. Aggregate mapped data to produce store_totals.
4. Publish the worksheet once the deliverable is complete.

## Retrieved Lessons
- **tool-based-data-expansion-mapping**: Follow a structured workflow of expansion, mapping, and aggregation.
- **dependency-r09-r15**: Prioritize resource-efficient processing to avoid irreversible failures.
- **dependency-r09-r07**: Ensure mapping (map_lines) precedes aggregation (aggregate) to generate valid totals.

## Execution Checklist
1. **Check for source_rows**: Confirm `source_rows` is available. If not, use `base_worksheet` as the source data for `map_lines`.
2. **Map financial lines**: Execute `map_lines` to assign reporting lines to original postings using `base_worksheet` as input.
3. **Aggregate totals**: Call `aggregate` to produce `store_totals` from `mapped_rows`.
4. **Publish worksheet**: Submit the worksheet for publication when `store_totals` is materialized and all prerequisites are met.

## Cautions
- Avoid redundant expansions (e.g., reapplying `expand_store` after it's already expanded).
- Ensure `map_lines` is called before `aggregate` to generate valid `store_totals`.
- Monitor work unit consumption to avoid exceeding the 5-unit limit.
- If `source_rows` is missing, do not attempt `map_lines` until it is available.
- Publication is conditional on meeting the deliverable criteria and having sufficient work units.

Current observations and environment feedback always override this skill.