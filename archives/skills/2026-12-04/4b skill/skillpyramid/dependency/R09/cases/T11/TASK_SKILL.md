# Source Posting Mapping

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Map original postings to their period, store, source account, and signed amount using the base worksheet and available expansions.

## Possible Strategies
1. **Expand Required Groups**: Use `expand_account` and `expand_period` to materialize account and period details if not already expanded.
2. **Map Lines**: Apply `map_lines` to assign reporting lines to original postings, incorporating period, store, and account details.
3. **Publish**: Submit the worksheet when `source_rows` with the required details are present.

## Retrieved Lessons
- **Data Expansion**: Expand account and period groups to ensure prerequisite data is available (tool-based-data-expansion-mapping).
- **Output Validation**: Ensure `map_lines` is applied after necessary expansions to generate `mapped_rows` (dependency-r09-r07).
- **Starting Stock Utilization**: Leverage `store_expanded` from starting stock to avoid redundant operations (dependency-r09-r12).

## Execution Checklist
1. **Check Available Outputs**: Confirm `store_expanded` is already available (from starting stock).
2. **Expand Account and Period**: If `account_expanded` or `period_expanded` are missing, call `expand_account` and `expand_period`.
3. **Map Lines**: Apply `map_lines` to assign reporting lines to original postings, ensuring period, store, and account details are included.
4. **Publish**: Submit the worksheet when `source_rows` with the required details are present in `available_outputs`.

## Cautions
- **Avoid Redundant Operations**: Do not reapply already performed expansions or mappings.
- **Prerequisite Checks**: Ensure `map_lines` is called only after necessary expansions are completed.
- **Resource Constraints**: Monitor work units and calls to avoid exceeding limits.