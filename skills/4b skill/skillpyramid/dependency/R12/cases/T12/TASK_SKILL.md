# Mapped Rows Generation for Year-End Adjustments

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `mapped_rows` by assigning reporting lines to source accounts while preserving the year-end adjustment batch's separate entries, including equal signed amounts.

## Possible Strategies
1. **Expand Store**: Use `expand_store` to expose store-level grouping, ensuring source rows are accessible.
2. **Map Lines**: Apply `map_lines` to assign reporting lines to source accounts using the attached dictionary.
3. **Publish**: Submit the worksheet once `mapped_rows` is generated and the deliverable criteria are met.

## Retrieved Lessons
- **Group Expansion**: `expand_store` is critical to expose source rows when they are initially missing.
- **Dictionary Attachment**: `dictionary_attached` is already in the starting stock, so `load_dictionary` is unnecessary.
- **Minimal Calls**: Follow the "fewest calls" rule by avoiding redundant operations like `expand_period` or `aggregate`.

## Execution Checklist
1. **Confirm Store Expansion**: Apply `expand_store` to ensure store-level grouping is exposed, making source rows available.
2. **Apply Map Lines**: Execute `map_lines` to assign reporting lines to source accounts using the attached dictionary.
3. **Verify Mapped Rows**: Ensure `mapped_rows` is produced and meets the requirement to preserve batch entries.
4. **Publish**: Submit the worksheet via `publish` once all conditions are satisfied.

## Cautions
- **Avoid Redundant Expansions**: Do not use `expand_period` or `expand_account` unless required by the environment.
- **Preserve Batch Entries**: Ensure the mapping process does not merge or alter the year-end adjustment batch's separate entries.
- **Check Dictionary Status**: Confirm `dictionary_attached` is present before applying `map_lines`.
- **Work Unit Management**: Use work units efficiently to avoid exceeding the limit (3 work units available).

Current observations and environment feedback always override this skill.