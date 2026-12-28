# Source Posting Publication

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate source_rows with period, store, source account, and signed amount by expanding store, mapping lines, and publishing.

## Possible Strategies
1. **Expand Groups**: Apply expand_store, expand_account, and expand_period in sequence to generate required expanded outputs.
2. **Load Dictionary**: Attach the account dictionary to enable mapping and aggregation.
3. **Map Lines**: Assign reporting lines to source accounts using the loaded dictionary.
4. **Publication**: Submit the worksheet for delivery once all required outputs are materialized.

## Retrieved Lessons
- **Group Expansion**: Expanding store, account, and period groups in sequence ensures required outputs (store_expanded, account_expanded, period_expanded) are present.
- **Dictionary Loading**: Attaching the account dictionary enables accurate mapping of source accounts.
- **Mapping Lines**: Assigning reporting lines to source accounts ensures data is structured correctly for publication.
- **Publication**: Submit the worksheet once all required outputs (source_rows, store_expanded, account_expanded, period_expanded) are validated.

## Execution Checklist
1. **Check Store Expansion**: Confirm store_expanded is present in available_outputs (already in starting_stock).
2. **Expand Account Group**: Apply `expand_account` to generate account_expanded if not already present.
3. **Expand Period Group**: Apply `expand_period` to generate period_expanded if not already present.
4. **Load Dictionary**: Use `load_dictionary` to attach the account dictionary.
5. **Map Lines**: Apply `map_lines` to assign reporting lines to source accounts.
6. **Validate Outputs**: Ensure source_rows, store_expanded, account_expanded, and period_expanded are present in available_outputs.
7. **Publish**: Use `publish` to submit the worksheet for delivery.

## Cautions
- Avoid reapplying previously executed operations (e.g., `expand_store` is already present in starting_stock).
- Ensure data fields (period, store, source account, signed amount) match the target requirements before publication.
- Missing prerequisites (e.g., `dictionary_attached`) void the candidate and end the order.
- Single-use operations (e.g., `map_lines`) cannot be reapplied after failure.
- Current observations and environment feedback always override this skill.