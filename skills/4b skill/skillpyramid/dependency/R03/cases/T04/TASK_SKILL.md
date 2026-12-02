# Workflow-Driven Store Total Generation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate period-specific store totals by expanding groups, mapping lines, indexing accounts, and aggregating data, ensuring the final output meets the required deliverable.

## Possible Strategies
1. **Expand Groups**: Begin by expanding period and store groups to materialize the necessary groupings for aggregation.
2. **Index Accounts**: Build an account index to link source accounts to supplier record keys.
3. **Map Lines**: Assign reporting lines to original postings after dictionary attachment.
4. **Aggregate Totals**: Use the `aggregate` tool to produce `store_totals` by grouping data appropriately.
5. **Publish**: Submit the worksheet when `store_totals` is validated and all required outputs are present.

## Retrieved Lessons
- **workflow-driven-worksheet-preparation**: Emphasizes sequential tool application (expand_store → expand_period → index_accounts → map_lines → aggregate) for structured output generation.
- **dependency-r03-r10**: Confirms that `expand_account`, `index_accounts`, `expand_period`, and `map_lines` are sufficient to produce `mapped_rows` when executed in sequence.
- **dependency-r03-r15**: Highlights that `aggregate` is necessary for `store_totals`, which requires proper grouping and indexing.

## Execution Checklist
1. **Expand Period Group**: Use `expand_period` to materialize the period key (produces `period_expanded`).  
2. **Expand Store Group**: Use `expand_store` to materialize the store key (produces `store_expanded`).  
3. **Index Accounts**: Apply `index_accounts` to build the account index (produces `account_index`).  
4. **Map Lines**: Execute `map_lines` to assign reporting lines (produces `mapped_rows`).  
5. **Aggregate Totals**: Run `aggregate` to generate `store_totals` (produces `store_totals`).  
6. **Publish**: Confirm `store_totals` is present and meets the target deliverable, then use `publish` to submit the worksheet.  

**State Checks**:  
- Ensure `period_expanded` and `store_expanded` are present before aggregation.  
- Verify `account_index` is available before mapping lines.  
- Confirm `mapped_rows` is generated before aggregation.  
- Validate `store_totals` matches the required format (one total per period/store/reporting line).  

## Cautions
- **Single-Use Processing**: Do not reapply tools already performed (e.g., `expand_period` cannot be rerun).  
- **Prerequisite Checks**: Ensure all tools (e.g., `index_accounts`) are completed before proceeding to `map_lines`.  
- **Work Unit Management**: Use work units efficiently, as each tool application consumes one.  
- **Publication Criteria**: Only publish when `store_totals` is fully validated and all required outputs are present.  

Current observations and environment feedback always override this skill.