# Build Account Index

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate a batch index linking source account codes to supplier record keys using the `index_accounts` tool, ensuring the account dictionary is loaded if missing.

## Possible Strategies
1. **Check for dictionary attachment**: Verify if `dictionary_attached` is present in `available_outputs`. If not, use `load_dictionary` to attach the account dictionary.
2. **Apply index_accounts**: Use the `index_accounts` tool to generate the `account_index` output.
3. **Publish**: Submit the worksheet for publication once `account_index` is available in `available_outputs`.

## Retrieved Lessons
- **use-specific-tool-for-required-output**: Directly apply `index_accounts` to produce `account_index` when the required output is critical for publication.
- **dependency-r11-r02**: `index_accounts` requires `dictionary_attached` to succeed; load it if missing.

## Execution Checklist
1. **Inspect available outputs**: Use `inspect` to confirm `dictionary_attached` is present. If missing:
   - **Load dictionary**: Execute `load_dictionary` to attach the account dictionary.
2. **Apply index_accounts**: Execute `index_accounts` to generate `account_index`.
3. **Verify output**: Confirm `account_index` is in `available_outputs` via `inspect`.
4. **Publish**: Execute `publish` to submit the worksheet for the deliverable.

## Cautions
- **Prerequisite check**: Ensure `dictionary_attached` is loaded before using `index_accounts`; missing prerequisites void the candidate.
- **Single-use processing**: Reapplying `index_accounts` after it has been used voids the candidate.
- **Work unit constraints**: Each operation consumes one work unit; plan steps to stay within the allocated 2 work units.
- **Publication dependency**: `publish` is only valid when `account_index` is explicitly generated.

Current observations and environment feedback always override this skill.