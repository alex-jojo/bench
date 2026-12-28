# Generate Mapped Rows for Reporting Lines

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign reporting lines to source accounts using the base worksheet and store expansion to generate the required `mapped_rows` output.

## Possible Strategies
1. Load the account dictionary to establish mapping relationships.
2. Build an account index to link source accounts to supplier records.
3. Apply `map_lines` to assign reporting lines to source rows.
4. Publish when `mapped_rows` is successfully generated.

## Retrieved Lessons
- **tool-driven-output-generation**: Sequential application of tools (load_dictionary → index_accounts → map_lines) ensures dependencies are met.
- **dependency-r03-r20**: Ensure `source_rows` are explicitly sourced from `base_worksheet` rather than derived outputs.
- **dependency-r03-r09**: Load dictionary when `base_worksheet` and `store_expanded` are available.

## Execution Checklist
1. **Check prerequisites**: Confirm `store_expanded` is already expanded (from starting stock).
2. **Load dictionary**: Use `load_dictionary` to attach the account dictionary (`dictionary_attached`).
3. **Build account index**: Apply `index_accounts` to link source accounts to supplier records.
4. **Map lines**: Use `map_lines` to assign reporting lines to source rows from `base_worksheet`.
5. **Validate output**: Inspect to confirm `mapped_rows` is present and matches the target.
6. **Publish**: Submit the worksheet via `publish` when all requirements are met.

## Cautions
- Missing `dictionary_attached` or `account_index` voids the order.
- Ensure `base_worksheet` contains `source_rows` for mapping.
- Do not reuse tools once applied (single-use rule).
- If `source_rows` are missing, recheck `base_worksheet` as the source.