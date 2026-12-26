# Source Posting Preparation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Prepare the worksheet to deliver one original posting per row with its period, store, source account, and signed amount by expanding grouping structures, attaching the account dictionary, and mapping lines.

## Possible Strategies
1. **Expand Grouping Structures**: Apply `expand_account`, `expand_period`, and `expand_store` to materialize required expanded groups.
2. **Attach Dictionary**: Use `load_dictionary` to attach the account dictionary to the workbook.
3. **Map Lines**: Use `map_lines` to assign reporting lines to original postings, generating `mapped_rows`.
4. **Publish**: Submit the worksheet for publication once all prerequisites are met.

## Retrieved Lessons
- **publication-workflow-preparation**: Ensure expanded groups and dictionary attachment before publication.
- **dependency-r01-r03**: `expand_account` directly produces `account_expanded`, sufficient for target-oriented processing.
- **dependency-r01-r05**: `map_lines` generates `mapped_rows` when `load_dictionary` and `expand_account` are applied.

## Execution Checklist
1. **Expand Account**: Call `expand_account` to generate `account_expanded`.
2. **Expand Period**: Call `expand_period` to generate `period_expanded`.
3. **Expand Store**: Call `expand_store` to generate `store_expanded`.
4. **Load Dictionary**: Call `load_dictionary` to attach the account dictionary.
5. **Map Lines**: Call `map_lines` to assign reporting lines, producing `mapped_rows`.
6. **Publish**: Call `publish` to submit the worksheet when `mapped_rows` are present and the worksheet meets the deliverable criteria.

## Cautions
- Avoid reapplying already-performed operations (e.g., `expand_account` if already called).
- Ensure `account_expanded`, `period_expanded`, `store_expanded`, and `dictionary_attached` are present before mapping.
- Monitor work units and release candidates to avoid exceeding limits.
- If `publish` is rejected, verify all prerequisites (expanded groups, dictionary) are present and no operations are duplicated.