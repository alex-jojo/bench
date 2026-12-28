# Assign Reporting Lines to Source Postings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign a reporting line to each source posting in the base worksheet, generating the required `mapped_rows` output for publication.

## Possible Strategies
1. Expand the store group to materialize `store_expanded`.
2. Load the account dictionary to enable accurate line mapping.
3. Apply `map_lines` to assign reporting lines to source postings.
4. Publish the worksheet once all prerequisites are satisfied.

## Retrieved Lessons
- **`expand_store`**: Required to materialize `store_expanded` (missing in initial state).
- **`load_dictionary`**: Necessary to attach the account dictionary for accurate mapping.
- **`map_lines`**: Directly produces `mapped_rows`, the target output.
- **Hierarchical grouping**: Period → account → store expansion sequence ensures data alignment.

## Execution Checklist
1. **Check for missing outputs**: Confirm `store_expanded` is missing and expand it using `expand_store`.
2. **Load dictionary**: Use `load_dictionary` to attach the account dictionary (required for mapping).
3. **Apply mapping**: Use `map_lines` to assign reporting lines to source postings.
4. **Validate output**: Ensure `mapped_rows` is generated and meets criteria.
5. **Publish**: Submit the worksheet for publication once all deliverables are validated.

## Cautions
- **Missing `store_expanded`**: Expanding the store group is mandatory to avoid candidate voiding.
- **Dictionary attachment**: `load_dictionary` must be applied before `map_lines` to ensure accurate line assignment.
- **Single-use processing**: Reapplying tools like `expand_store` or `load_dictionary` voids the candidate.
- **Publication criteria**: Ensure `mapped_rows` is explicitly validated before submission.

Current observations and environment feedback always override this skill.