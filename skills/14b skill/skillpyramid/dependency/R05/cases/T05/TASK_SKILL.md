# Reporting Line Assignment Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Process worksheet data to deliver original postings with reporting lines assigned to each source account, producing the `mapped_rows` output.

## Possible Strategies
Expand required groups to expose source data, use mapping tool to assign reporting lines, and publish the resulting mapped rows. Prioritize loading the dictionary and expanding groups to fulfill prerequisites for mapping.

## Retrieved Lessons
- **group-expansion-key-materialization**: Expanding worksheet groups is critical for exposing required outputs like `source_rows`.
- **dependency-r05-r07**: `map_lines` depends on prerequisite data availability (e.g., `dictionary_attached` and `source_rows`).
- **dependency-r05-r08**: Generating `source_rows` often requires group expansions.
- **dependency-r05-r10**: Reporting line mapping requires `source_rows` to be accessible.

## Execution Checklist
1. **Verify prerequisites**: Ensure `dictionary_attached` and `source_rows` are available. If not:
   - Apply `load_dictionary` to attach the account dictionary.
   - Apply `expand_store` to generate `source_rows` (if missing).
2. **Apply `map_lines`**: Assign reporting lines to postings, producing `mapped_rows`.
3. **Confirm deliverable**: Verify `mapped_rows` is present in `available_outputs`.
4. **Publish**: Submit the worksheet using the `publish` tool.

## Cautions
- Avoid reusing already-performed expansions (e.g., `account_expanded` is already in starting_stock; do not re-expand unless necessary).
- Ensure work units are sufficient for required operations (3 units used for `load_dictionary`, `expand_store`, and `map_lines`).
- Verify prerequisites (e.g., `dictionary_attached`, `source_rows`) before applying `map_lines` to avoid voiding the candidate.
- If `source_rows` cannot be generated via `expand_store`, consider alternative expansions (e.g., `expand_period` or `expand_account`) or check if they are already available in `starting_stock`.

Current observations and environment feedback always override this skill.