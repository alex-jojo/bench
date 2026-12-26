# Ledger Close: Source Posting Extraction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Extract original postings with period, store, source account, and signed amount details by expanding groups and publishing the worksheet.

## Possible Strategies
1. Expand the store group to access store-specific data.
2. Map lines to assign reporting lines to original postings.
3. Publish the worksheet once the required outputs are available.

## Retrieved Lessons
- **Group Expansion and Publication Pattern**: Expand a group (store) to materialize its output (store_expanded) before publishing.
- **Reporting-line Assignment via Dictionary and Store Expansion**: Load the account dictionary and expand the store to enable mapping of reporting lines.

## Execution Checklist
1. **Expand Store**: Apply `expand_store` to materialize `store_expanded` (required for mapping lines).
2. **Map Lines**: Use `map_lines` to assign reporting lines to original postings, producing `mapped_rows`.
3. **Publish**: Submit the worksheet for publication once `mapped_rows` and `store_expanded` are available.

## Cautions
- Ensure no prior operations have already been applied that would void the current steps.
- Verify that all required expansions (store) are performed before mapping lines.
- Check that the worksheet meets the deliverable criteria (source_rows with period, store, account, and signed amount) before publishing.