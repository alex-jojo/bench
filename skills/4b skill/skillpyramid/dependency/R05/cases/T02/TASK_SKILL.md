# Attach Account Dictionary

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Attach the account dictionary to the worksheet to meet the deliverable requirements and publish the worksheet.

## Possible Strategies
1. Use the `load_dictionary` tool to attach the account dictionary.
2. Verify the dictionary is attached using `inspect`.
3. Publish the worksheet once the dictionary is confirmed attached.

## Retrieved Lessons
- **dependency-r05-r17**: Loading the dictionary is a prerequisite for mapping, but here the task is solely about attaching the dictionary.
- **dependency-r05-r12**: Applying `load_dictionary` can void the candidate if the dictionary is already attached, so verify its presence.
- **dependency-r05-r08**: Expanding account, period, and store groups is prerequisite for publication when the deliverable requires raw source data.

## Execution Checklist
1. **Check resources**: Ensure sufficient work units (2 available).
2. **Call `load_dictionary`**: Attach the supplied account dictionary to the workbook.
3. **Inspect worksheet**: Confirm `dictionary_attached` is present.
4. **Publish worksheet**: Submit the worksheet for delivery when `dictionary_attached` is verified.

## Cautions
- Ensure the dictionary is correctly loaded before publishing; check resources to avoid exceeding work units.
- If `load_dictionary` is already applied (e.g., in the base worksheet), reapplying it will void the candidate.
- Publication requires `dictionary_attached` to be present; failure to meet this condition ends the order.