# Attach Account Dictionary and Publish

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Attach the correct account dictionary to the worksheet and publish it once the deliverable is complete.

## Possible Strategies
1. Use the `load_dictionary` tool to attach the account dictionary if it is not already present.
2. Verify that the `dictionary_attached` output is present.
3. Publish the worksheet when the required output is confirmed.

## Retrieved Lessons
- **workflow-driven-worksheet-preparation**: Attach the dictionary using `load_dictionary` and ensure it is part of the required outputs.
- **dependency-r03-r09**: The `load_dictionary` tool must be applied to attach the account dictionary when the target output is `dictionary_attached`.
- **dependency-r03-r08**: The sequence of expanding groups is not required for this task, as the focus is on attaching the dictionary.

## Execution Checklist
1. **Check if `dictionary_attached` is present**: If not, call `load_dictionary` to attach the account dictionary.
2. **Verify `dictionary_attached` is present**: Confirm the dictionary is correctly attached.
3. **Publish the worksheet**: Submit the worksheet for the requested delivery once the dictionary is attached.

## Cautions
- Do not reapply `load_dictionary` after it has been used, as it voids the candidate.
- Ensure the dictionary is correctly attached; missing or incorrect data will prevent publication.
- Only apply `load_dictionary` if the dictionary is missing from the worksheet.
- Publication ends the order, so ensure all required outputs are present before submitting.