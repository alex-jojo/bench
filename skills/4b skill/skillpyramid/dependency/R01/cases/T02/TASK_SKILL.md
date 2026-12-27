# Load and Publish Account Dictionary

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Attach the account dictionary to the base worksheet and publish it for the batch, ensuring the required output `dictionary_attached` is present.

## Possible Strategies
1. Use `load_dictionary` to attach the account dictionary.
2. Verify `dictionary_attached` is present in available outputs.
3. Publish the worksheet once the dictionary is attached.

## Retrieved Lessons
- **dependency-r01-r04**: `load_dictionary` is the only tool producing `dictionary_attached`, making it critical for this task.
- **hierarchical-grouping-and-dictionary-processing-for-publication**: Emphasizes direct attachment of the dictionary as the primary step before publication.

## Execution Checklist
1. **Check available outputs**: Confirm `dictionary_attached` is missing (as per initial observation).
2. **Apply `load_dictionary`**: Attach the account dictionary to the workbook.
3. **Verify `dictionary_attached`**: Ensure it is now present in available_outputs.
4. **Publish**: Submit the worksheet for publication once the dictionary is attached.

## Cautions
- Do not perform group expansions (`expand_account`, `expand_period`, etc.) unless explicitly required by the task.
- Ensure no redundant operations (e.g., `map_lines`, `aggregate`) are applied, as they are irrelevant for this deliverable.
- The `base_worksheet` already contains the supplier's batch, so no additional data loading is needed.
- Publication is valid only after `dictionary_attached` is successfully attached.