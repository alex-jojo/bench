# Account Index Delivery Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver the `account_index` output by ensuring the account dictionary is loaded before building the index, then publishing the result.

## Possible Strategies
1. Load the account dictionary to establish mapping references
2. Build the account index using `index_accounts`
3. Verify the worksheet contains the required output
4. Publish the completed worksheet

## Retrieved Lessons
- **load_dictionary** must be applied before **index_accounts** to resolve dependency gaps (from dependency-r07-r12)
- **index_accounts** produces the required `account_index` output (from group-expansion-indexing-prerequisites)
- Work unit and call limits require precise sequencing (from framework constraints)

## Execution Checklist
1. **Check available_outputs**: Confirm `dictionary_attached` is missing (initially missing from observation)
2. **Apply load_dictionary**: Attach the account dictionary to the workbook
3. **Inspect worksheet**: Verify `dictionary_attached` appears in available_outputs
4. **Apply index_accounts**: Build the batch index linking source accounts to supplier record keys
5. **Inspect worksheet**: Confirm `account_index` is present in available_outputs
6. **Publish**: Submit the worksheet when requirements are met

## Cautions
- Requires exactly 2 work units (1 for load_dictionary, 1 for index_accounts)
- Needs 3 calls (load_dictionary, index_accounts, inspect/publish)
- Cannot reuse if dictionary is already attached or index is pre-existing
- Failure to load dictionary before indexing voids the candidate

Current observations and environment feedback always override this skill.