# Attach Dictionary and Publish

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Attach the account dictionary to the worksheet and publish the worksheet once the required output is confirmed.

## Possible Strategies
1. Use the `load_dictionary` tool to attach the supplied account dictionary to the workbook.
2. Verify that the `dictionary_attached` output is produced after the dictionary is loaded.
3. Publish the worksheet when the required output is confirmed and no conflicting operations have invalidated the worksheet.

## Retrieved Lessons
- **`load_dictionary`**: Directly attaches the dictionary to the workbook, producing `dictionary_attached` as the required output.
- **`publish`**: Submits the worksheet for the deliverable once the required output is confirmed.

## Execution Checklist
1. **Load the account dictionary**: Execute `load_dictionary` to attach the dictionary to the workbook.
2. **Verify `dictionary_attached`**: Use `inspect` to confirm that `dictionary_attached` is present in the worksheet.
3. **Publish the worksheet**: Execute `publish` to submit the worksheet for the deliverable, ensuring the required output is met.

## Cautions
- Ensure no prior operations (e.g., `expand_account`, `expand_store`, or `expand_period`) have invalidated the dictionary attachment.
- Publication is only valid when `dictionary_attached` is present and no conflicting operations (e.g., `aggregate`, `map_lines`) have been applied.
- Do not reapply `load_dictionary` if the dictionary is already attached (as indicated by the initial `dictionary_attached` in `starting_stock`).

Current observations and environment feedback always override this skill.