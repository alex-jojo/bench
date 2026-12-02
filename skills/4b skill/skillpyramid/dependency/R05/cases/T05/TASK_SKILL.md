# Reporting-Line Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign reporting lines to source accounts using the worksheet's data and account dictionary.

## Possible Strategies
1. Load the account dictionary to establish mappings.
2. Expand the store group to access source rows.
3. Apply mapping to assign reporting lines.
4. Publish the completed worksheet.

## Retrieved Lessons
- **Dictionary Attachment**: `load_dictionary` must be called first to link accounts to supplier records.
- **Store Expansion**: `expand_store` is required to access source rows for mapping.
- **Sequential Processing**: `map_lines` depends on both `dictionary_attached` and `store_expanded` being available.
- **Publication Condition**: The worksheet meets the deliverable (mapped rows) after `map_lines` is applied, allowing `publish` to succeed.

## Execution Checklist
1. **Load Dictionary**: Call `load_dictionary` to attach the account dictionary. This is required before mapping can occur.
2. **Expand Store**: Call `expand_store` to materialize `store_expanded`, which provides access to source rows needed for mapping.
3. **Map Lines**: Call `map_lines` to assign reporting lines to source accounts, producing `mapped_rows`.
4. **Publish**: Submit the worksheet for publication once `mapped_rows` is generated and the worksheet meets the deliverable criteria.

## Cautions
- Ensure `load_dictionary` is called before `map_lines` to establish necessary mappings.
- Verify that `store_expanded` is available before attempting to map lines, as it provides the source rows required for the task.
- If `source_rows` are missing, expanding the store is critical to generate the required data.
- The worksheet must meet the deliverable criteria (i.e., `mapped_rows` is present) before publication.
- If any prerequisite is missing, the order will fail, and the agent must retry with the correct sequence.