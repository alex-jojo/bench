# Source Posting Hierarchical Processing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Extract original postings with period, store, source account, and signed amount details by expanding hierarchical groups (period → account → store), loading account dictionaries, and publishing the final `source_rows` output.

## Possible Strategies
1. Expand period, account, and store groups sequentially to materialize `period_expanded`, `account_expanded`, and `store_expanded`.
2. Load the account dictionary to link source accounts to supplier records.
3. Map posting lines to assign reporting lines and generate `mapped_rows` (which replaces `source_rows`).
4. Validate all required outputs are present before publishing.

## Retrieved Lessons
- **Hierarchical Grouping**: Expand groups in order (period → account → store) to ensure data alignment (hierarchical-grouping-and-processing-for-publication).
- **Dictionary Loading**: Use `load_dictionary` to attach account dictionaries before mapping (dependency-r08-r20).
- **Publication Requirements**: `publish` succeeds only when `source_rows` (or `mapped_rows`) is explicitly validated (dependency-r08-r20).

## Execution Checklist
1. **Expand Period Group**: Use `expand_period` to materialize `period_expanded`.
2. **Expand Account Group**: Use `expand_account` to materialize `account_expanded`.
3. **Expand Store Group**: Use `expand_store` to materialize `store_expanded`.
4. **Load Account Dictionary**: Use `load_dictionary` to attach the account dictionary.
5. **Map Posting Lines**: Use `map_lines` to assign reporting lines and generate `mapped_rows` (which fulfills `source_rows` requirements).
6. **Publish**: Use `publish` once all outputs are validated.

## Cautions
- **Order Sensitivity**: Expansions must follow period → account → store to avoid candidate voiding.
- **Single-Use Processing**: Reapplying `expand_period`, `expand_account`, or `expand_store` voids the candidate.
- **Dictionary Prerequisites**: `load_dictionary` requires `account_index` (already available) to function.
- **Publication Validation**: Ensure `mapped_rows` (or `source_rows`) is explicitly confirmed before submitting.

Current observations and environment feedback always override this skill.