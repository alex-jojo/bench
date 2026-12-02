# Account Index Delivery

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver the batch index linking source accounts to supplier record keys by executing the `index_accounts` tool and publishing the worksheet.

## Possible Strategies
1. **Check for Existing Output**: Inspect `available_outputs` to confirm `account_index` is not already present.
2. **Execute Indexing**: If `account_index` is missing, apply `index_accounts` to generate it from the base worksheet.
3. **Publish Worksheet**: Submit the worksheet for delivery once `account_index` is available.

## Retrieved Lessons
- **Avoid Redundancy**: Use `inspect` to verify `account_index` absence before executing `index_accounts` (from `dependency-r01-r14`).
- **Fallback Expansion**: If `index_accounts` fails, reuse `expand-group-publish` for account expansion and publication (from `expand-group-publish`).

## Execution Checklist
- **Inspect Outputs**: Use `inspect` to confirm `account_index` is not in `available_outputs`.  
- **Run Indexing**: Apply `index_accounts` to create `account_index` from the base worksheet.  
- **Publish**: Use `publish` to submit the worksheet once `account_index` is generated.  

## Cautions
- **Prerequisite Check**: Ensure `base_worksheet` is present in `starting_stock` before executing `index_accounts`.  
- **Work Unit Limit**: `index_accounts` consumes 1 work unit; ensure sufficient units (minimum 1 required).  
- **No Redundancy**: Skip `index_accounts` if `account_index` is already present in `available_outputs`.  
- **Fallback**: If `index_accounts` fails, use `expand-group-publish` for account expansion and publication.  

Current observations and environment feedback always override this skill.