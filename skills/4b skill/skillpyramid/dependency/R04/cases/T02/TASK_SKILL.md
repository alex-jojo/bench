# Load Dictionary and Publish

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Attach the account dictionary to the worksheet and submit it for publication once the required output is confirmed.

## Possible Strategies
1. Use the `load_dictionary` tool to attach the account dictionary.
2. Verify that `dictionary_attached` is present in available outputs.
3. Submit the worksheet via `publish` after confirming all prerequisites.

## Retrieved Lessons
- **load_dictionary**: Directly produces the required output `dictionary_attached`.
- **publication-pipeline-coordination**: Ensures that the worksheet is ready for publication after necessary steps.
- **group-expansion-for-publication**: Avoids unnecessary expansions unless required.

## Execution Checklist
1. Check that `dictionary_attached` is missing from available_outputs.
2. Call `load_dictionary` to attach the account dictionary.
3. Confirm `dictionary_attached` is now present in available_outputs.
4. Use `publish` to submit the worksheet for delivery.

## Cautions
- Avoid redundant expansions or mappings unless required.
- Ensure the dictionary is correctly attached before publication to prevent workflow failure.
- Do not skip steps that are prerequisites for successful publication.