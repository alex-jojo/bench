# Process Store Totals

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Aggregate store data into period-specific totals with reporting line details using worksheet tools.

## Possible Strategies
1. Load the account dictionary to establish mapping relationships
2. Index accounts to link source data with supplier records
3. Map source postings to reporting lines using available data
4. Aggregate totals by period and store
5. Publish the final worksheet when requirements are met

## Retrieved Lessons
- **tool-based-data-expansion-mapping**: Follow expansion → mapping → aggregation sequence for structured data workflows
- **dependency-r09-r15**: Map lines requires source_rows to be present in available_outputs
- **dependency-r09-r03**: Store expansion directly produces account_expanded for publication

## Execution Checklist
1. **Load dictionary** (load_dictionary) to attach account definitions
2. **Index accounts** (index_accounts) to create source-account links
3. **Check for source_rows**: If available, proceed to map lines (map_lines); otherwise, skip this step
4. **Map lines** (map_lines) to assign reporting lines to source postings
5. **Aggregate** (aggregate) to produce store_totals by period/store combinations
6. **Publish** (publish) when store_totals is materialized and prerequisites are met

## Cautions
- Ensure source_rows is available before attempting map_lines (if required)
- Avoid reapplying tools already performed by the supplier
- Monitor work unit usage for multi-step processing
- If map_lines fails due to missing source_rows, consider alternative paths (e.g., direct aggregation from store_expanded)
- Publication is conditional on meeting deliverable requirements and having valid outputs