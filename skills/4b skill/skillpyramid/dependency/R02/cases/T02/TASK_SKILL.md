# Dictionary Attachment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Attach the account dictionary to the worksheet to meet the required deliverable of `dictionary_attached`.

## Possible Strategies
1. Use the `load_dictionary` tool to attach the supplied account dictionary.
2. Verify the `dictionary_attached` output is generated.
3. Publish the worksheet once the dictionary is successfully attached.

## Retrieved Lessons
- **dependency-r02-r06**: The sequence of `load_dictionary` is critical for generating `dictionary_attached`, which is the required output.
- **group-hierarchy-initialization**: While group expansions (e.g., `expand_account`) are often prerequisites for downstream tools, this task only requires the dictionary attachment, so expansions are not necessary here.

## Execution Checklist
- **Check**: The worksheet contains `base_worksheet` (initially provided).
- **Action**: Call `load_dictionary` to attach the account dictionary.
- **Check**: Confirm `dictionary_attached` is present in available outputs.
- **Action**: Call `publish` to submit the worksheet for delivery.

## Cautions
- Ensure no conflicting operations (e.g., expansions) are performed before attaching the dictionary.
- Verify `dictionary_attached` is present before publishing to avoid voiding the candidate.
- If `dictionary_attached` is already present, skip `load_dictionary` to save work units.