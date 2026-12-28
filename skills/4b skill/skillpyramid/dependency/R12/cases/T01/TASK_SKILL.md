# Account Index Generation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate the batch index linking each source account code to its supplier record key using the base worksheet and required tools.

## Possible Strategies
1. **Load Dictionary**: Attach the account dictionary to the workbook to enable mapping and indexing.
2. **Index Accounts**: Use the `index_accounts` tool to create the required `account_index` output.
3. **Publish**: Submit the worksheet for delivery once the `account_index` is generated and validated.

## Retrieved Lessons
- **load_dictionary**: Required to attach the account dictionary before using `index_accounts` (dependency-r12-r14).
- **index_accounts**: Produces `account_index` when prerequisites like `dictionary_attached` are met (dependency-r12-r09).
- **publish**: Valid when the worksheet contains the required output (`account_index`) and meets deliverable criteria (workflow-driven-deliverable-resolution).

## Execution Checklist
1. **Check for dictionary_attached**: If missing, apply `load_dictionary` to attach the account dictionary.
2. **Apply index_accounts**: Use the `index_accounts` tool to generate `account_index` after `dictionary_attached` is present.
3. **Verify account_index**: Ensure `account_index` is produced and available in the worksheet.
4. **Publish**: Submit the worksheet for delivery when `account_index` is validated.

## Cautions
- **Prerequisite Check**: Ensure `dictionary_attached` is present before applying `index_accounts`; missing prerequisites void the candidate.
- **Single Use**: Applying `index_accounts` after it has been used voids the candidate. Reuse pre-existing outputs where possible.
- **Environment Feedback**: Always prioritize current observations over predefined steps. If `dictionary_attached` is already present, skip `load_dictionary`.

Current observations and environment feedback always override this skill.