# Ledger Close: Aggregate by Period and Store

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Perform financial worksheet aggregation by period and store, ensuring year-end adjustment entries remain distinct and signed totals are correctly calculated.

## Possible Strategies
1. **Load Dictionary**: Attach the account dictionary if missing to enable proper mapping.
2. **Index Accounts**: Generate `account_index` if not already present to link accounts to supplier records.
3. **Map Lines**: Assign reporting lines to source postings using `map_lines` if `mapped_rows` are missing.
4. **Aggregate**: Use `aggregate` to produce `store_totals` by period and store.
5. **Publish**: Submit the worksheet for delivery once `store_totals` are validated.

## Retrieved Lessons
- **Group Hierarchy Initialization**: Expand period, store, and account groups to materialize metadata (already expanded in starting stock).
- **Aggregation Logic (dependency-r02-r07)**: Sequence `index_accounts` → `map_lines` → `aggregate` to ensure prerequisites are met.
- **Mapping Requirements (dependency-r02-r08)**: Ensure `account_expanded`, `period_expanded`, and `store_expanded` are available before mapping.

## Execution Checklist
1. **Check Dictionary**:  
   - If `dictionary_attached` is missing, run `load_dictionary` to attach the account dictionary.

2. **Check Account Index**:  
   - If `account_index` is missing, run `index_accounts` to build the batch index.

3. **Check Mapped Rows**:  
   - If `mapped_rows` is missing, run `map_lines` to assign reporting lines using `account_expanded`, `period_expanded`, and `account_index`.

4. **Aggregate Totals**:  
   - Run `aggregate` to produce `store_totals` by grouping on period and store.

5. **Publish Results**:  
   - Use `publish` to submit the worksheet once `store_totals` meet the deliverable criteria.

## Cautions
- **No Prior Aggregation**: Ensure `aggregate` is not already applied, as it is single-use and voids the candidate.
- **Dictionary Loading**: Verify `dictionary_attached` is loaded before mapping to avoid missing prerequisites.
- **Preserve Adjustments**: Ensure year-end adjustment entries (with equal signed amounts) remain distinct during aggregation.
- **Order Dependency**: `index_accounts` must precede `map_lines`, and `map_lines` must precede `aggregate`.
- **Resource Limits**: Monitor work units and release candidates to avoid exceeding constraints.

Current observations and environment feedback always override this skill.