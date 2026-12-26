# Account Index Generation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate a batch index linking source account codes to supplier record keys using the base worksheet's data.

## Possible Strategies
1. Apply `index_accounts` to directly produce the required `account_index` output.  
2. Validate that `account_index` is generated and matches the required format.  
3. Publish the worksheet once the output is confirmed.

## Retrieved Lessons
- **data-processing-and-publication-workflow**: Sequence of indexing and publishing is sufficient for this task.  
- **dependency-r02-r04**: `index_accounts` directly creates `account_index` when applied to the base worksheet.  
- **dependency-r02-r06**: `load_dictionary` is implicitly satisfied by the starting stock, enabling accurate mapping.

## Execution Checklist
1. **Check prerequisites**: Ensure `base_worksheet` is available and no prior `index_accounts` operations have been performed.  
2. **Apply `index_accounts`**: Execute the tool to generate `account_index`.  
3. **Verify output**: Confirm `account_index` is present in the worksheet's available outputs.  
4. **Publish**: Submit the worksheet for delivery using `publish` once the output is validated.  

## Cautions
- **Single-use constraint**: `index_accounts` cannot be reapplied after it has been used.  
- **Prerequisite check**: Ensure `dictionary_attached` is already present in the starting stock (as required by the task).  
- **Work unit management**: Use remaining work units efficiently, as each tool application consumes one.  
- **Publication validation**: Only publish when `account_index` is confirmed as the final output.  

Current observations and environment feedback always override this skill.