# Year-End Adjustment Totals Processing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate signed totals per period, store, and reporting line from year-end adjustment batches while preserving individual entries.

## Possible Strategies
1. Load account dictionary to enable mapping
2. Index accounts to link to supplier records
3. Map source rows to reporting lines
4. Aggregate mapped data into store_totals
5. Publish final output when requirements are met

## Retrieved Lessons
- **load_dictionary** is required before **index_accounts** (dependency-r07-r06)
- **index_accounts** must precede **map_lines** to establish batch index (dependency-r07-r07)
- **map_lines** must occur before **aggregate** to ensure mapped rows are available (dependency-r07-r07)
- **aggregate** produces the required **store_totals** output (dependency-r07-r07)
- **inspect** should verify all prerequisites before aggregation (dependency-r07-r19)

## Execution Checklist
1. **Check missing outputs**: Confirm **account_index**, **mapped_rows**, and **store_totals** are missing
2. **Load dictionary**: Use `load_dictionary` to attach account dictionary
3. **Index accounts**: Execute `index_accounts` to build batch index
4. **Map lines**: Run `map_lines` to assign reporting lines to postings
5. **Verify mapping**: Use `inspect` to confirm **mapped_rows** is available
6. **Aggregate totals**: Apply `aggregate` to produce **store_totals** with period/store/reporting line grouping
7. **Publish output**: Use `publish` when worksheet contains valid **store_totals** with signed totals and preserved entries

## Cautions
- Do not skip **load_dictionary** or **index_accounts** - missing prerequisites void the candidate
- Ensure **map_lines** completes before aggregation to maintain entry preservation
- Monitor work units (4 available) - aggregation is resource-intensive
- Verify **inspect** confirms all required outputs are present before publishing
- Preserve source_rows by avoiding operations that overwrite individual entries
- If aggregation fails, recheck mapping completeness and index validity