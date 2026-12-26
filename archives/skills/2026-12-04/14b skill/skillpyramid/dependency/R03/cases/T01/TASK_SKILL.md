# Account Index Generation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate the `account_index` output by mapping source accounts to supplier record keys using the `index_accounts` tool.

## Possible Strategies
1. Confirm base worksheet contains source account data
2. If dictionary is missing, load it first using `load_dictionary`
3. Execute `index_accounts` to produce `account_index`
4. Verify `account_index` meets deliverable requirements
5. Publish completed worksheet

## Retrieved Lessons
- **index-accounts**: Requires `dictionary_attached` to be present in the worksheet. If missing, use `load_dictionary` first.
- **dependency-r03-r17**: `index_accounts` must be completed before any mapping operations, though not required here.
- **dependency-r03-r01**: While store expansion is sometimes needed, it is not required for this specific deliverable.

## Execution Checklist
1. Inspect worksheet to check if `dictionary_attached` is present
2. If missing, run `load_dictionary` to attach the account dictionary
3. Run `index_accounts` to generate `account_index`
4. Confirm `account_index` appears in `available_outputs`
5. Use `publish` to submit the completed worksheet

## Cautions
- Verify `dictionary_attached` is present before running `index_accounts` to avoid voiding the candidate
- Monitor work unit consumption (max 2 units available)
- Do not attempt to expand store or account groups unless required for downstream operations
- If `index_accounts` fails, inspect remaining resources and retry if work units remain

Current observations and environment feedback always override this skill.