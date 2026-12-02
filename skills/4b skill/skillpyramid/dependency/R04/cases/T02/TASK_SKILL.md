# Attach Account Dictionary

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Attach the required account dictionary to the worksheet and publish the worksheet once the dictionary is successfully attached.

## Possible Strategies
1. Use the `load_dictionary` tool to attach the account dictionary.
2. Verify that the output `dictionary_attached` is produced.
3. Publish the worksheet when the required output is achieved.

## Retrieved Lessons
- `load_dictionary` is the correct tool to attach the account dictionary.
- `publish` is used to submit the worksheet once the required output is present.

## Execution Checklist
1. **Check available outputs**: Ensure `dictionary_attached` is not already present (it is initially missing).
2. **Apply `load_dictionary`**: This tool attaches the supplied account dictionary to the workbook.
3. **Verify `dictionary_attached`**: Confirm the output is produced after applying `load_dictionary`.
4. **Publish**: Submit the worksheet for the requested delivery once `dictionary_attached` is confirmed.

## Cautions
- Ensure the account dictionary is correctly attached; avoid redundant operations that consume work units.
- Do not reapply `load_dictionary` if it has already been used in this order.
- Work units are limited (2 available), so only necessary operations should be performed.
- Publication is only valid when `dictionary_attached` is present and the worksheet meets the deliverable criteria.

Current observations and environment feedback always override this skill.