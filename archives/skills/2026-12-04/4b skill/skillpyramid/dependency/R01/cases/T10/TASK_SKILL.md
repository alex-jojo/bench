# Store Close Submission Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `store_totals` by expanding account, period, and store groups, mapping reporting lines, and publishing results for the "Store close schedule" work order.

## Possible Strategies
1. Expand account, period, and store groups to materialize required structures.
2. Map reporting lines using the attached dictionary.
3. Aggregate totals by period and store.
4. Publish the finalized worksheet.

## Retrieved Lessons
- **Group Expansion**: Expand account (`expand_account`), period (`expand_period`), and store (`expand_store`) groups to ensure correct grouping for aggregation.
- **Dictionary Attachment**: Use `load_dictionary` to attach the account dictionary (already in starting stock).
- **Mapping Lines**: Apply `map_lines` to assign reporting lines after dictionary attachment.
- **Aggregation**: Use `aggregate` to generate `store_totals` with correct period/store breakdowns.
- **Publication**: Submit the worksheet once all prerequisites are met.

## Execution Checklist
1. **Expand Grouping Structures**:
   - Call `expand_account` to generate `account_expanded`.
   - Call `expand_period` to generate `period_expanded`.
   - Call `expand_store` to generate `store_expanded`.

2. **Map Reporting Lines**:
   - Call `map_lines` to produce `mapped_rows` using the attached dictionary.

3. **Aggregate Totals**:
   - Call `aggregate` to generate `store_totals` by period and store.

4. **Publish Results**:
   - Call `publish` to submit the worksheet for delivery.

## Cautions
- **Avoid Reapplication**: Do not reapply operations already performed (e.g., `expand_account` if already called).
- **Dictionary Verification**: Ensure `dictionary_attached` is present before mapping.
- **Aggregation Keys**: Confirm aggregation grouping keys match deliverable requirements (period/store/reporting line).
- **Resource Limits**: Monitor work units and release candidates to avoid exceeding limits.
- **Missing Outputs**: If `account_expanded`, `period_expanded`, or `store_expanded` are missing, expand them before proceeding.

Current observations and environment feedback always override this skill.