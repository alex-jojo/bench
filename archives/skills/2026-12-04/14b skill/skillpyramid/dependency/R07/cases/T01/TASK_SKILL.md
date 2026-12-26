# Account Index Handoff Strategy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate the `account_index` output by linking source account codes to supplier record keys using the base worksheet, with minimal processing steps.

## Possible Strategies
Directly apply `index_accounts` to produce the required `account_index` output, ensuring all prerequisites (like `dictionary_attached`) are met first. If `dictionary_attached` is missing, use `load_dictionary` to attach it before indexing.

## Retrieved Lessons
- **dependency-r07-r04**: Confirms that `index_accounts` can produce `account_index` directly from the base worksheet when prerequisites are met.
- **hierarchical-data-materialization-workflow**: Emphasizes prerequisite checks (e.g., `dictionary_attached`) before indexing.
- **dependency-r07-r12**: Warns that `index_accounts` will fail if `dictionary_attached` is not present, requiring `load_dictionary` first.

## Execution Checklist
1. **Verify prerequisites**:
   - Check if `dictionary_attached` is present in `available_outputs` via `inspect`.
   - If missing, use `load_dictionary` to attach the account dictionary (consumes 1 work unit).
2. **Generate account index**:
   - Apply `index_accounts` to the base worksheet (consumes 1 work unit).
   - Confirm `account_index` is now in `available_outputs`.
3. **Publish**:
   - Use `publish` to submit the worksheet once `account_index` matches the required deliverable.

## Cautions
- **Prerequisite validation**: Skipping `load_dictionary` when `dictionary_attached` is missing will void the `index_accounts` operation.
- **Work unit limits**: Ensure at least 2 work units are available (1 for `load_dictionary`, 1 for `index_accounts`).
- **Single-use operations**: Reusing `load_dictionary` or `index_accounts` after application will end the order.

Current observations and environment feedback always override this skill.