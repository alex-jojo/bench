# Build Account Index

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Create a batch index linking source accounts to supplier record keys by applying the `index_accounts` tool and ensuring the output meets the deliverable requirements.

## Possible Strategies
1. **Load Dictionary First**: Since `dictionary_attached` is missing from the starting stock, use `load_dictionary` to attach the account dictionary before applying `index_accounts`.
2. **Apply Index Tool**: Use `index_accounts` to generate the required `account_index` output.
3. **Publish Upon Completion**: Submit the worksheet for publication once `account_index` is confirmed in `available_outputs`.

## Retrieved Lessons
- **tool-driven-output-materialization-and-publication-workflow**: Ensure tools are applied in the correct order to generate required outputs.
- **dependency-r07-r04**: `index_accounts` requires `dictionary_attached`, which must be explicitly loaded if missing.

## Execution Checklist
1. **Check for Dictionary**: If `dictionary_attached` is not present in `available_outputs`, call `load_dictionary`.
2. **Apply Index Accounts**: Execute `index_accounts` to generate `account_index`.
3. **Verify Output**: Confirm `account_index` is present in `available_outputs`.
4. **Publish Worksheet**: Use `publish` to submit the worksheet once the deliverable is complete.

## Cautions
- **Dictionary Dependency**: Ensure `dictionary_attached` is loaded before using `index_accounts` if it is missing.
- **Single-Use Processing**: Applying `index_accounts` again after it has been used will void the candidate and end the order.
- **No Redundant Steps**: Avoid unnecessary expansions or tools that do not contribute to the deliverable.

Current observations and environment feedback always override this skill.