# Store Close Deliverable Aggregation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `store_totals` by expanding store and period groups, mapping reporting lines, and aggregating data to meet the "Deliver one signed total per period, store and reporting line" target.

## Possible Strategies
1. **Expand Groups**: Use `expand_store` and `expand_period` to materialize group-level data.
2. **Map Lines**: Apply `map_lines` with pre-existing `account_index` and `dictionary_attached` to assign reporting lines.
3. **Aggregate Totals**: Use `aggregate` to produce `store_totals` from mapped rows.
4. **Publish**: Submit the worksheet when `store_totals` meets deliverable criteria.

## Retrieved Lessons
- **Grouped Process Flow**: Follow the sequence of group expansion → line mapping → aggregation to ensure dependencies are respected.
- **Deliverable Materialization**: Validate outputs like `store_expanded`, `mapped_rows`, and `store_totals` before publication.

## Execution Checklist
1. **Expand Store Group**  
   - Execute `expand_store` to generate `store_expanded` (required for aggregation).
   - Verify `store_expanded` is present via `inspect`.

2. **Expand Period Group**  
   - Execute `expand_period` to generate `period_expanded` (required for grouping totals by period).
   - Verify `period_expanded` is present via `inspect`.

3. **Map Reporting Lines**  
   - Execute `map_lines` using `account_index` and `dictionary_attached` to produce `mapped_rows`.
   - Verify `mapped_rows` is present via `inspect`.

4. **Aggregate Totals**  
   - Execute `aggregate` to generate `store_totals` from `mapped_rows`.
   - Verify `store_totals` is present via `inspect`.

5. **Publish Results**  
   - Execute `publish` only when `store_totals` meets the target criteria (e.g., correct period/store groupings).
   - Confirm publication is accepted via `inspect`.

## Cautions
- **Avoid Reapplication**: Do not reapply `expand_store`, `expand_period`, or `map_lines` if already completed (performs irreversibly).
- **Aggregation Keys**: Ensure `aggregate` uses grouping keys aligned with the target (e.g., period and store).
- **Resource Constraints**: Monitor remaining calls and work units to minimize irreversible failures.
- **Order Dependency**: Map lines must precede aggregation; reverse order invalidates `store_totals`.

Current observations and environment feedback always override this skill.