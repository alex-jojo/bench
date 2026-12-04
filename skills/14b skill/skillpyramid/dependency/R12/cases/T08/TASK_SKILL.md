# Year-End Adjustment Aggregation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Data aggregation with grouping (period, store, reporting line) while preserving year-end adjustment entries as separate signed amounts

## Possible Strategies
1. Verify source_rows availability through existing expansions
2. Load account dictionary if missing
3. Map postings to reporting lines if required
4. Aggregate by period/store/reporting line
5. Publish store_totals output

## Retrieved Lessons
- Group expansion ensures required outputs (source_rows) are available for downstream operations
- Dictionary attachment is prerequisite for mapping lines to reporting categories
- Aggregation produces store_totals by grouping on period, store, and reporting line keys

## Execution Checklist
1. **Verify prerequisites**:
   - Confirm source_rows is available in starting_stock
   - Check if dictionary_attached exists (use inspect if needed)

2. **Load dictionary if missing**:
   - If dictionary_attached is not present, apply load_dictionary

3. **Map postings to reporting lines**:
   - Apply map_lines to source_rows to produce mapped_rows
   - This step is required to assign reporting line categorization

4. **Aggregate by grouping keys**:
   - Apply aggregate with grouping keys: period, store, reporting line
   - This produces the required store_totals output

5. **Publish final output**:
   - Use publish when store_totals is available and meets deliverable requirements

## Cautions
- Cannot reuse operations already performed by supplier (check available_outputs first)
- Year-end adjustment entries must remain separate with equal signed amounts during aggregation
- Work units and calls are limited resources (4 work units, 6 calls available)
- Avoid applying map_lines if reporting line categorization is already complete
- Verify store_totals contains exactly one signed total per period/store/reporting line combination

Current observations and environment feedback always override this skill.