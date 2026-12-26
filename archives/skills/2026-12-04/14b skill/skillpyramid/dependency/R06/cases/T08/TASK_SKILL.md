# Worksheet Aggregation Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Structured data processing to deliver store totals with period/store/reporting line granularity while preserving year-end adjustment entries

## Possible Strategies
1. Use the sequence: load_dictionary → index_accounts → map_lines → aggregate → publish
2. Verify all prerequisites (dictionary_attached, account_index, mapped_rows) before aggregation
3. Ensure aggregation parameters preserve adjustment batch entries

## Retrieved Lessons
- From dependency-r06-r07: "Index Accounts → Map Lines → Aggregate → Publish" sequence is optimal for generating store_totals
- From dependency-r06-r10: Mapping lines requires account_index and source_rows (available through store_expansion)
- From data-preparation-output-workflow: Maintain dependency order and validate output availability before processing

## Execution Checklist
1. **Verify Initial State**:
   - Confirm availability of: account_expanded, period_expanded, store_expanded, source_rows
   - Check for missing: dictionary_attached, account_index, mapped_rows, store_totals

2. **Load Dictionary** (if missing):
   - Execute `load_dictionary` to attach account dictionary (required for indexing)

3. **Index Accounts**:
   - Run `index_accounts` to create account_index (links postings to supplier records)

4. **Map Lines**:
   - Execute `map_lines` to assign reporting lines to source rows (requires account_index and source_rows)

5. **Aggregate Data**:
   - Apply `aggregate` with grouping keys: period, store, reporting line
   - Ensure parameters preserve adjustment batch entries as separate signed amounts

6. **Publish Output**:
   - Execute `publish` when store_totals is available in available_outputs
   - Confirm output matches delivery requirements (one signed total per period/store/reporting line)

## Cautions
- Work unit budget (4 units) must cover all processing steps
- Avoid redundant expansions (account_expanded, period_expanded, store_expanded already available)
- Aggregation parameters must explicitly preserve adjustment entries
- Dictionary attachment is required for indexing (even if not explicitly mentioned in task instruction)
- Verify output availability after each step to avoid voiding operations

Current observations and environment feedback always override this skill.