# Attach Account Dictionary

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Attach the correct account dictionary to a worksheet to meet the deliverable requirement of "dictionary_attached".

## Possible Strategies
1. **Verify Dictionary Availability**: Confirm the account dictionary is available in the supplied materials.
2. **Apply `load_dictionary` Tool**: Use the `load_dictionary` tool to attach the dictionary to the worksheet.
3. **Validate Output**: Ensure the output "dictionary_attached" appears in the worksheet's available_outputs.
4. **Publish Worksheet**: Submit the worksheet for delivery once the dictionary is successfully attached.

## Retrieved Lessons
- **workflow-driven-deliverable-resolution**: Apply tools in sequence to generate required outputs and validate deliverables.
- **dependency-r12-r08**: Expanding groups (e.g., `expand_store`) is not required here, as the dictionary attachment is the sole deliverable.

## Execution Checklist
- **Check for "dictionary_attached"**: If not present, apply `load_dictionary` to attach the account dictionary.
- **Apply `load_dictionary`**: This tool directly produces the required output "dictionary_attached".
- **Confirm Output**: Verify that "dictionary_attached" is in the worksheet's available_outputs.
- **Publish**: Submit the worksheet for delivery when the dictionary is successfully attached.

## Cautions
- Ensure the dictionary matches the batch's account structure to avoid voiding the candidate.
- Avoid redundant operations on already attached dictionaries.
- Do not apply `load_dictionary` if the dictionary is already attached, as it will void the candidate.
- Publication is only valid when "dictionary_attached" is present in available_outputs.