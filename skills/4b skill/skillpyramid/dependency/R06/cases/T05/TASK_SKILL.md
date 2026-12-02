# Assign Reporting Lines to Source Accounts

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign reporting lines to source accounts using the base worksheet and account_expanded data, ensuring the required output mapped_rows is generated and published.

## Possible Strategies
1. **Load the account dictionary** to attach the necessary account definitions.
2. **Build the account index** to link source accounts to supplier record keys.
3. **Apply map_lines** to assign reporting lines to source accounts, producing mapped_rows.
4. **Publish** the worksheet once mapped_rows is generated.

## Retrieved Lessons
- **tool-based-output-publication**: Apply a tool (map_lines) to generate the required output (mapped_rows) and then publish.
- **dependency-r06-r06**: Sequentially apply load_dictionary, index_accounts, and map_lines to produce mapped_rows.
- **dependency-r06-r05**: Ensure account_expanded is available and avoid overwriting source_rows if it's critical for the deliverable.

## Execution Checklist
1. **Check for dictionary attachment**: If `dictionary_attached` is not present, apply `load_dictionary` to attach the account dictionary.
2. **Build account index**: Apply `index_accounts` to create the account index, which is required for `map_lines`.
3. **Assign reporting lines**: Apply `map_lines` to generate `mapped_rows`, ensuring it replaces `source_rows` as per the deliverable requirements.
4. **Publish**: Use `publish` to submit the worksheet for delivery once `mapped_rows` is present in `available_outputs`.

## Cautions
- **Preserve source_rows**: If the deliverable requires original postings, ensure `source_rows` is explicitly retained before applying `map_lines`.
- **Check prerequisites**: Ensure `dictionary_attached` and `account_index` are available before applying `map_lines`.
- **Avoid redundant expansions**: Only expand groups (e.g., `expand_store`) if necessary for contextual mapping, as redundant expansions may invalidate prior steps.
- **Publication condition**: `publish` is only triggered when `mapped_rows` is present in `available_outputs`.

Current observations and environment feedback always override this skill.