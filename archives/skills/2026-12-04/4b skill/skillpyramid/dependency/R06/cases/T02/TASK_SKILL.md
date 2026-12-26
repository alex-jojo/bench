# Load Dictionary and Publish

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Attach the required account dictionary to the worksheet and submit it for delivery, ensuring the "dictionary_attached" output is present.

## Possible Strategies
1. Apply the `load_dictionary` tool to attach the supplied account dictionary.
2. Verify the dictionary is successfully attached (output `dictionary_attached` is in `available_outputs`).
3. Use `publish` to submit the worksheet, which succeeds if the required output is present.

## Retrieved Lessons
- **tool-based-output-publication**: Apply a tool to generate the required output (`dictionary_attached`) and then publish.
- **tool-output-publish**: Directly use `load_dictionary` to produce the needed output and trigger publication.

## Execution Checklist
1. **Apply `load_dictionary`**: Attach the account dictionary to the workbook. This generates the `dictionary_attached` output.
2. **Validate output**: Confirm `dictionary_attached` is present in `available_outputs` after tool application.
3. **Publish**: Submit the worksheet using `publish`, which succeeds when the required output is present.

## Cautions
- Avoid redundant operations (e.g., reapplying `load_dictionary` after it has been used).
- Ensure the dictionary is explicitly attached before publishing to prevent invalidation of the candidate.
- Do not perform additional processing (e.g., expansions or mappings) if they are irrelevant to the deliverable.
- The `publish` step is conditional on the presence of `dictionary_attached`; no further actions are needed once it is confirmed.

Current observations and environment feedback always override this skill.