# Worksheet Aggregation Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Process hierarchical worksheet data to produce store totals grouped by period, store, and reporting line using expansion, mapping, and aggregation.

## Possible Strategies
1. Expand store groups to expose source rows
2. Map postings to reporting lines using available account index
3. Aggregate mapped data by period, store, and reporting line
4. Publish when store_totals is materialized

## Retrieved Lessons
- From structured-hierarchical-data-processing: Unlock nested data through expansion sequences before mapping and aggregation
- From dependency-r06-r05: Ensure account indexing and store expansion precede mapping operations
- From dependency-r06-r07: Confirm aggregation sequence when account index and mapped rows are available

## Execution Checklist
1. **Verify Prerequisites**:
   - Confirm base_worksheet, account_index, and dictionary_attached are present in starting_stock
   - Check that source_rows is missing from available_outputs

2. **Expand Store Group**:
   - Apply `expand_store` to unlock store_expanded and expose source_rows
   - Consumes 1 work unit and 1 call

3. **Map Posting Lines**:
   - Execute `map_lines` using source_rows and account_index to produce mapped_rows
   - Consumes 1 work unit and 1 call

4. **Aggregate Data**:
   - Apply `aggregate` with grouping keys (period, store, reporting line) to produce store_totals
   - Consumes 1 work unit and 1 call

5. **Final Verification**:
   - Confirm store_totals is present in available_outputs
   - Ensure no voided candidates from incorrect operation order

6. **Publish Deliverable**:
   - Use `publish` to submit worksheet when all required outputs are met
   - Costs 0 work units

## Cautions
- Single-use operations void the candidate if reused
- Must verify prerequisites before applying processing steps
- Work units and calls are limited resources (5 units, 7 calls available)
- Avoid expanding account/period groups unless explicitly required for grouping keys
- Publication requires explicit presence of store_totals in available_outputs

Current observations and environment feedback always override this skill.