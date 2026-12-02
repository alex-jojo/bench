# Dictionary Attachment Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Attach the account dictionary to a worksheet to meet the required output "dictionary_attached" with minimal tool calls.

## Possible Strategies
1. Use `load_dictionary` to attach the account dictionary when "dictionary_attached" is missing.
2. Verify the dictionary is attached and confirm the worksheet meets deliverable criteria before publishing.

## Retrieved Lessons
- **grouped-tool-application-for-output-materialization**: Sequential application of tools to resolve grouping constraints and generate deliverables.
- **structured-tool-sequence-for-output-materialization**: Systematic workflow composition to ensure dependencies are met.

## Execution Checklist
1. **Check Missing Outputs**: Confirm "dictionary_attached" is missing from the worksheet.
2. **Attach Dictionary**: Call `load_dictionary` to attach the account dictionary.
3. **Verify Attachment**: Ensure "dictionary_attached" is present in the worksheet.
4. **Publish**: Submit the worksheet for delivery once the required output is achieved.

## Cautions
- Avoid redundant operations; only call `load_dictionary` if "dictionary_attached" is missing.
- Ensure the dictionary is correctly attached without violating resource constraints.
- Do not apply other tools (e.g., `expand_account`, `aggregate`) unless explicitly required by the task.
- Publication is mandatory once the worksheet meets the deliverable criteria.

Current observations and environment feedback always override this skill.