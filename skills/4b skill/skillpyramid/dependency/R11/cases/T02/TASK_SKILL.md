# Handoff Account Dictionary

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Attach the supplied account dictionary to the worksheet to fulfill the target deliverable of "Hand off the worksheet with the correct account dictionary attached for this batch."

## Possible Strategies
1. Confirm the `dictionary_attached` output is missing from `available_outputs`.
2. Apply the `load_dictionary` tool to attach the supplied account dictionary.
3. Verify `dictionary_attached` is now present in `available_outputs`.
4. Publish the worksheet once the required output is achieved.

## Retrieved Lessons
- **use-specific-tool-for-required-output**: Use `load_dictionary` directly to generate `dictionary_attached` when it is missing.
- **dependency-r11-r04**: The `load_dictionary` tool is explicitly tied to producing `dictionary_attached`, which is critical for this deliverable.

## Execution Checklist
1. **Check available_outputs**: Confirm `dictionary_attached` is not present (initially missing as per observation).
2. **Apply `load_dictionary`**: Execute the tool to attach the supplied dictionary.
3. **Verify output**: Ensure `dictionary_attached` appears in `available_outputs` after the tool is applied.
4. **Publish**: Submit the worksheet for delivery once `dictionary_attached` is confirmed.

## Cautions
- Avoid reapplying `load_dictionary` if `dictionary_attached` is already present.
- Ensure the dictionary is supplied in `starting_stock` (confirmed in the task context).
- Publication is only valid when `dictionary_attached` is explicitly generated, not when it is preloaded.

Current observations and environment feedback always override this skill.