# Close Ledger per Period, Store, and Reporting Line

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Perform ledger closure by expanding store groups, mapping postings to reporting lines, aggregating totals, and publishing results per period, store, and reporting line.

## Possible Strategies
1. **Expand Store Group**: Use `expand_store` to materialize store-level data (required for aggregation).
2. **Index Accounts**: Build an account index to link postings to supplier records.
3. **Map Lines**: Assign reporting lines to original postings using `map_lines`.
4. **Aggregate Totals**: Use `aggregate` to produce `store_totals` by period, store, and reporting line.
5. **Publish**: Submit the worksheet once `store_totals` is generated and all prerequisites are met.

## Retrieved Lessons
- **Expand Store First**: `store_expanded` is required for `map_lines` and `aggregate` (dependency-r07-r10).
- **Sequence of Tools**: `index_accounts` → `map_lines` → `aggregate` is critical for `store_totals` (dependency-r07-r07).
- **Single-Use Processing**: Tools like `expand_store` cannot be reapplied after use (dependency-r07-r02).

## Execution Checklist
1. **Expand Store Group**  
   - Use `expand_store` to generate `store_expanded` (required for mapping and aggregation).  
   - Verify `store_expanded` is available before proceeding.

2. **Index Accounts**  
   - Apply `index_accounts` to create `account_index` (prerequisite for `map_lines`).  
   - Confirm `account_index` is present in available outputs.

3. **Map Lines to Reporting Lines**  
   - Run `map_lines` to assign reporting lines using `account_index` and `source_rows` (available in starting stock).  
   - Ensure `mapped_rows` is produced.

4. **Aggregate Totals**  
   - Execute `aggregate` to generate `store_totals` by period, store, and reporting line.  
   - Validate `store_totals` is created and meets the target deliverable.

5. **Publish Results**  
   - Use `publish` to submit the worksheet once `store_totals` is finalized.  
   - Confirm publication is accepted (no missing outputs like `store_expanded`).

## Cautions
- **Store Expansion Required**: `store_expanded` must be explicitly generated via `expand_store` (dependency-r07-r02).  
- **Work Unit Constraints**: Each tool use consumes a work unit; plan steps to avoid exceeding remaining units.  
- **Prerequisite Order**: `expand_store` must precede `map_lines` and `aggregate` to ensure correct grouping.  
- **Publication Validation**: Ensure all required outputs (`store_expanded`, `account_index`, `mapped_rows`) are present before publishing.  

Current observations and environment feedback always override this skill.