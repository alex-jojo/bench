# Dictionary Attachment Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Attach the account dictionary to a worksheet to generate the required output "dictionary_attached" when the base worksheet is available and the target deliverable is unmet.

## Possible Strategies
1. **Check for Missing Output**: Verify that "dictionary_attached" is missing using the `inspect` tool.
2. **Apply Dictionary Attachment**: Use `load_dictionary` to attach the supplied account dictionary.
3. **Validate Completion**: Confirm "dictionary_attached" is present in the worksheet before proceeding to publication.
4. **Publish**: Submit the worksheet for delivery once the dictionary is successfully attached.

## Retrieved Lessons
- **work-order-processing-workflow**: Sequential application of tools (load_dictionary) to achieve the target output.
- **dependency-r08-r07**: Dictionary attachment is a prerequisite for mapping and aggregation, ensuring correct data linkage.

## Execution Checklist
1. **Check Current State**: Use `inspect` to confirm "dictionary_attached" is missing and the base worksheet is available.
2. **Attach Dictionary**: Execute `load_dictionary` to attach the account dictionary to the worksheet.
3. **Verify Attachment**: Inspect the worksheet to ensure "dictionary_attached" is now present.
4. **Publish Worksheet**: Use `publish` to submit the worksheet for the target deliverable once the dictionary is successfully attached.

## Cautions
- Avoid reapplying `load_dictionary` after it has been used, as it voids the candidate and ends the order.
- Ensure the dictionary is correctly attached without unnecessary expansions or mappings.
- If "dictionary_attached" is already present, skip this workflow to prevent redundant operations.
- Always verify the presence of "dictionary_attached" before publishing to meet the target deliverable.