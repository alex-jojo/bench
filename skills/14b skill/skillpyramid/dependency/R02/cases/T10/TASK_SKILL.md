# Store Close Schedule Processing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Hierarchical financial data aggregation to deliver `store_totals` grouped by period, store, and reporting line.

## Possible Strategies
1. Expand nested groups (period, store, account) to unlock data layers
2. Map source postings to reporting lines
3. Aggregate mapped data by period-store-reporting-line triplets
4. Publish when store_totals meets deliverable

## Retrieved Lessons
- **hierarchical-data-processing-workflow**: Sequential expansion (period → store → account), indexing, mapping, and aggregation patterns
- **dependency-r02-r06**: Reporting line assignment requires dictionary_attachment and account_index prerequisites
- **dependency-r02-r10**: Store expansion precedes account expansion to unlock source_rows
- **dependency-r02-r05**: Indexing must precede mapping operations

## Execution Checklist
1. **Verify expansions**:
   - Use `inspect` to check if `period_expanded`, `store_expanded`, and `account_expanded` exist in available_outputs
   - If missing, apply `expand_period`, `expand_store`, and `expand_account` in sequence (each only once)

2. **Confirm source data**:
   - Ensure `source_rows` is available (derived from `account_expanded`)

3. **Map reporting lines**:
   - Apply `map_lines` to assign reporting lines to source postings (requires `dictionary_attached` and `account_index` from starting_stock)

4. **Aggregate data**:
   - Execute `aggregate` with grouping keys: period, store, reporting line
   - Verify `store_totals` appears in available_outputs

5. **Publish deliverable**:
   - Use `publish` when `store_totals` meets required format for period-store-reporting-line triples

## Cautions
- Never reapply expansions (e.g., `expand_account`) after outputs exist - this voids the candidate
- Ensure work_units ≥ 5 before executing full workflow (expands + map + aggregate)
- Verify `dictionary_attached` and `account_index` are present in starting_stock before mapping
- Do not exceed remaining_calls limit (7) - prioritize expansions first
- Aggregation requires mapped_rows; verify this exists before calling `aggregate`

Current observations and environment feedback always override this skill.