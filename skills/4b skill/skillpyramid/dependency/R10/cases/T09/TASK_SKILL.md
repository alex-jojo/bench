# Source Posting Formatting

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Format worksheet data to deliver original postings with period, store, source account, and signed amount details per row.

## Possible Strategies
1. Expand store, account, and period groups to access detailed metadata.
2. Map original postings to include required fields using `map_lines`.
3. Validate worksheet meets delivery criteria before publishing.

## Retrieved Lessons
- Use `index_accounts` and `load_dictionary` to prepare data for mapping.
- `map_lines` directly produces `mapped_rows` with required fields.
- Publication is conditional on all deliverable criteria being met.

## Execution Checklist
1. **Check prerequisites**: Ensure `account_index` and `dictionary_attached` are available. If not, apply `index_accounts` and `load_dictionary`.
2. **Map lines**: Use `map_lines` to assign reporting lines, ensuring period, store, source account, and signed amount are included.
3. **Verify output**: Confirm `mapped_rows` contains the required fields per row.
4. **Publish**: Submit worksheet when `mapped_rows` meets the deliverable criteria.

## Cautions
- Cannot reprocess already completed operations (e.g., `index_accounts` or `map_lines`).
- Missing prerequisites (e.g., `dictionary_attached`) voids the operation.
- Publish only when worksheet strictly matches the target format.
- Use `inspect` to verify intermediate outputs before proceeding.