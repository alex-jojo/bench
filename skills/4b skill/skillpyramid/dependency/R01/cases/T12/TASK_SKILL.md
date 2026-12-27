# Map Year-End Adjustments to Reporting Lines

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign reporting lines to year-end adjustment postings while preserving the batch's separate entries, including equal signed amounts. Leverages pre-expanded period groups and an attached dictionary for efficient mapping.

## Possible Strategies
1. **Verify Source Availability**: Confirm `source_rows` exist in the base worksheet (from starting stock).
2. **Apply Mapping**: Use `map_lines` with the pre-loaded `account_index` and `dictionary_attached` to assign reporting lines.
3. **Preserve Batch Integrity**: Avoid aggregating or expanding year-end entries to maintain their distinct entries.

## Retrieved Lessons
- **Hierarchical Grouping**: Use pre-expanded `period_expanded` and `store_expanded` groups (from starting stock) to avoid redundant expansions.
- **Dictionary Attachment**: `dictionary_attached` is already present, eliminating the need for `load_dictionary`.
- **Single-Use Processing**: Apply `map_lines` only once; reusing operations voids the candidate.

## Execution Checklist
1. **Inspect Availability**: Use `inspect` to confirm `source_rows` are present in the base worksheet and `account_index`/`dictionary_attached` are available.
2. **Map Lines**: Apply `map_lines` to assign reporting lines to source accounts using the pre-loaded `account_index` and `dictionary_attached`.
3. **Validate Output**: Ensure `mapped_rows` is generated with preserved year-end batch entries.
4. **Publish**: Submit the worksheet via `publish` once all prerequisites are met.

## Cautions
- **Single-Use Constraint**: Once `map_lines` is applied, it cannot be reapplied. Missing `source_rows` invalidates the mapping.
- **Batch Preservation**: Do not use `aggregate` or `expand_account` on year-end entries; they must remain unaltered.
- **Resource Efficiency**: Minimize calls by leveraging pre-expanded groups and pre-loaded dictionaries.
- **Environment Override**: Current observations and feedback always take precedence over this skill's instructions.