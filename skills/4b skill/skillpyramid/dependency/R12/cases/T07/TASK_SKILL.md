# Reporting-Line Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign reporting lines to original postings using the worksheet's data and available tools, ensuring the final output meets the deliverable requirements.

## Possible Strategies
1. **Expand Period Group**: Open the period group to resolve period keys required for mapping.
2. **Load Dictionary**: Attach the account dictionary to ensure proper mapping logic.
3. **Map Lines**: Assign reporting lines to original postings using the expanded data and dictionary.
4. **Publish**: Submit the worksheet for delivery when all prerequisites are satisfied.

## Retrieved Lessons
- **dependency-r12-r05**: Loading the dictionary and expanding the period group are critical for successful line mapping.
- **dependency-r12-r06**: The `map_lines` tool requires the dictionary to be loaded and the period expanded to generate `mapped_rows`.
- **dependency-r12-r03**: Expanding the period group is sufficient to unlock the required output for publication.

## Execution Checklist
1. **Confirm Source Rows**: Ensure `source_rows` are present in the base worksheet (already available in starting stock).
2. **Expand Period Group**: Use `expand_period` to generate `period_expanded` (required for mapping).
3. **Load Dictionary**: Use `load_dictionary` to attach the account dictionary (required for mapping logic).
4. **Map Lines**: Use `map_lines` to assign reporting lines, producing `mapped_rows`.
5. **Publish**: Use `publish` to submit the worksheet when `mapped_rows` is generated and all prerequisites are met.

## Cautions
- **Period Expansion**: `expand_period` is necessary to resolve period keys required for mapping, even if `account_expanded` and `store_expanded` are already available.
- **Dictionary Loading**: `load_dictionary` must be performed before `map_lines` to ensure correct mapping logic.
- **Prerequisite Checks**: Verify that `period_expanded` and `dictionary_attached` are present before applying `map_lines`.
- **Publication Conditions**: Only publish when `mapped_rows` is generated and the worksheet meets the deliverable criteria.

Current observations and environment feedback always override this skill.