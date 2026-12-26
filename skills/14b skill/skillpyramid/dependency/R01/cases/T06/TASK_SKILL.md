# Store Close Schedule Processing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Structured-data-aggregation for deliverables requiring store-level totals grouped by period and reporting line.

## Possible Strategies
1. Expand account and store groups to unlock source data
2. Load account dictionary for mapping operations
3. Map source rows to reporting lines
4. Aggregate by period, store, and reporting line dimensions
5. Publish when store_totals is complete

## Retrieved Lessons
- work-order-processing-abstract: Establishes prerequisite validation and ordered execution of group expansions, dictionary attachment, and aggregation steps
- dependency-r01-r05: Demonstrates source row to reporting line mapping requires account expansion and dictionary loading
- dependency-r01-r08: Confirms account expansion is prerequisite for accessing source_rows
- dependency-r01-r20: Validates period/store dimensionality requirements for aggregation

## Execution Checklist
1. **Verify prerequisites**:
   - Confirm starting_stock contains base_worksheet and period_expanded
   - Check available_outputs for missing account_expanded, store_expanded, dictionary_attached, mapped_rows

2. **Expand account group**:
   - Use `expand_account` to produce account_expanded and unlock source_rows
   - Required for mapping operations (dependency-r01-r08)

3. **Expand store group**:
   - Use `expand_store` to produce store_expanded
   - Enables store-level grouping for aggregation

4. **Attach account dictionary**:
   - Use `load_dictionary` to produce dictionary_attached
   - Required prerequisite for map_lines (dependency-r01-r05)

5. **Map source rows to reporting lines**:
   - Use `map_lines` to produce mapped_rows
   - Depends on source_rows (from account_expanded) and dictionary_attached

6. **Aggregate by required dimensions**:
   - Use `aggregate` with grouping keys: period (from period_expanded), store (from store_expanded), reporting line (from mapped_rows)
   - Produces required store_totals output

7. **Publish worksheet**:
   - Use `publish` when store_totals is complete
   - No work units required for publication

## Cautions
- Must verify expansion operations haven't been pre-performed by supplier (check available_outputs)
- Aggregation requires mapped_rows prerequisite (dependency-r01-r05)
- Resource constraints: 6 work units and 8 calls available
- Avoid redundant expansions: period_expanded is already in starting_stock
- Publication requires complete fulfillment of deliverable outputs

Current observations and environment feedback always override this skill.