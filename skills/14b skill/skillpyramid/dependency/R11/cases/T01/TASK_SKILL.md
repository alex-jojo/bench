# Generate Account Index for Batch Delivery

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the `account_index` output by applying the `index_accounts` tool after ensuring the account dictionary is attached to the worksheet.

## Possible Strategies
Apply the `index_accounts` tool directly if the account dictionary is already attached. If not, first use `load_dictionary` to attach the dictionary, then apply `index_accounts`.

## Retrieved Lessons
- **index-accounts-for-batch-index**: Confirms that `index_accounts` requires both the supplier batch data (`base_worksheet`) and the attached account dictionary (`dictionary_attached`) to generate the `account_index` mapping.
- **apply-index-accounts-tool**: Demonstrates the direct application of `index_accounts` after ensuring prerequisites are met, including dictionary attachment.

## Execution Checklist
1. Use `inspect` to verify if `dictionary_attached` is present in available outputs. If not, apply `load_dictionary` to attach the account dictionary.
2. Apply `index_accounts` to generate the `account_index` mapping of source accounts to supplier record keys.
3. Confirm `account_index` appears in available outputs.
4. Use `publish` to submit the worksheet when `account_index` satisfies the deliverable.

## Cautions
- Ensure `dictionary_attached` is present before applying `index_accounts` to avoid voiding the operation.
- Verify work units are sufficient (minimum 2 required for dictionary attachment and indexing).
- Do not reuse `index_accounts` if it has already been applied in this worksheet.

Current observations and environment feedback always override this skill.