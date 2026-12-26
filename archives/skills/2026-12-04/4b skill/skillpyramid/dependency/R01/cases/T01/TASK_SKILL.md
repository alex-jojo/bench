# Account Index Generation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate a batch index linking source account codes to their supplier record keys using the `index_accounts` tool, ensuring the required output `account_index` is produced and published.

## Possible Strategies
1. Apply the `index_accounts` tool to directly generate the `account_index` output from the base worksheet.  
2. Verify the presence of `account_index` in available_outputs.  
3. Publish the worksheet once the required output is confirmed.  

## Retrieved Lessons
- **`index_accounts` directly produces `account_index`** (confirmed by the trajectory in `dependency-r01-r03` where `account_expanded` was sufficient for a similar task, though this case specifically requires `account_index`).  
- **Publication is valid when `account_index` is present** (as per `dependency-r01-r03` and `publication-workflow-preparation`).  
- **Avoid redundant expansions** (e.g., `expand_account`, `expand_store`, or `load_dictionary`) unless explicitly required by the task.  

## Execution Checklist
1. **Apply `index_accounts`**: Use the `index_accounts` tool to generate the `account_index` output.  
2. **Inspect outputs**: Confirm `account_index` is present in `available_outputs` using the `inspect` tool.  
3. **Publish**: Submit the worksheet for publication via the `publish` tool once `account_index` is validated.  

## Cautions
- **Do not apply redundant expansions** (e.g., `expand_account`, `expand_period`, or `expand_store`) unless explicitly required by the task.  
- **Ensure no prior `account_index` exists** to prevent invalidation of the release candidate.  
- **Avoid using `load_dictionary`** unless the task explicitly requires attaching a dictionary (not part of this specific deliverable).  
- **Check for work units** before applying operations; insufficient work units may render actions ineffective.  

Current observations and environment feedback always override this skill.