# Attach Account Dictionary for Batch Delivery

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Attach the account dictionary to the worksheet directly when the deliverable explicitly requires `dictionary_attached` and no group expansions are needed.

## Possible Strategies
- Load the dictionary directly using `load_dictionary` since the target output is explicitly required and no group expansions are mentioned in the task instruction.

## Retrieved Lessons
- **dependency-r10-r04**: Confirms that `load_dictionary` should be used when the dictionary is pre-attached, avoiding redundant expansions.  
- **expand-group**: Highlights that group expansions (store, period, account) are unnecessary here, as the deliverable does not require `source_rows`, `account_index`, or aggregated outputs.  
- **load_dictionary**: Directly produces `dictionary_attached`, which is the sole required output for this task.

## Execution Checklist
1. **Inspect** the worksheet to confirm `dictionary_attached` is not already in `available_outputs`.  
2. **Load the dictionary** using `load_dictionary` to attach it to the workbook.  
3. **Verify** that `dictionary_attached` appears in `available_outputs` after the operation.  
4. **Publish** the worksheet once the dictionary is attached and the required output is confirmed.  

## Cautions
- Assumes the account dictionary is available in `starting_stock` (as stated in the task instruction).  
- Avoids redundant group expansions (e.g., `expand_account`) that are not required for this deliverable.  
- If `dictionary_attached` is already present, publication can proceed immediately without additional steps.  

Current observations and environment feedback always override this skill.