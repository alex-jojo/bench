# Load Account Dictionary and Publish

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Attach the supplied account dictionary to the worksheet and submit it for delivery when the required output (`dictionary_attached`) is confirmed.

## Possible Strategies
1. Use the `load_dictionary` tool to attach the account dictionary.
2. Verify that `dictionary_attached` is present in the worksheet.
3. Submit the worksheet for publication using the `publish` tool.

## Retrieved Lessons
- **tool-driven-output-materialization-and-publication-workflow**: Ensure tools are applied in sequence to generate required outputs.
- **dependency-r07-r04**: The `load_dictionary` tool is necessary to produce `dictionary_attached` when it is not pre-existing.
- **dependency-r07-r02**: Publication requires explicit generation of `dictionary_attached`, not pre-existing data.

## Execution Checklist
1. **Check Initial State**: Confirm `dictionary_attached` is missing (as per `initially_missing_outputs`).
2. **Apply `load_dictionary`**: Attach the supplied account dictionary to the worksheet.
3. **Verify Output**: Ensure `dictionary_attached` is now present in `available_outputs`.
4. **Publish Worksheet**: Submit the worksheet for delivery using `publish` once `dictionary_attached` is confirmed.

## Cautions
- Only use `load_dictionary` if `dictionary_attached` is not already present (as indicated by `initially_missing_outputs`).
- Avoid redundant operations (e.g., unnecessary expansions or mappings) that do not contribute to the deliverable.
- Confirm `dictionary_attached` is explicitly generated before publishing to prevent candidate voids.
- Do not skip `load_dictionary` if it is a required output, as skipping it would prevent publication.

Current observations and environment feedback always override this skill.