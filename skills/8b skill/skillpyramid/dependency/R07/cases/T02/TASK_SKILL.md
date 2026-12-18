# Dictionary Attachment Handoff Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Attach the account dictionary to the worksheet batch and publish the worksheet to fulfill the delivery requirement.

## Possible Strategies
1. **Direct Dictionary Attachment**: Use `load_dictionary` to attach the dictionary since it is the only required output. 
2. **Validation Check**: Confirm the dictionary is missing before applying `load_dictionary` to avoid redundant steps.
3. **Final Publication**: Submit the worksheet immediately after attaching the dictionary, as no additional processing is needed.

## Retrieved Lessons
- **Critical Precondition**: `load_dictionary` must be applied before `publish` (dependency-r07-r09). 
- **Direct Attachment**: The dictionary can be attached directly without intermediate expansions or mappings (dependency-r07-r04). 
- **Resource Efficiency**: This workflow uses minimal calls (1 for `load_dictionary`, 1 for `publish`) and work units (2 total).

## Execution Checklist
- **Confirm Missing Dictionary**: Use `inspect` to verify `dictionary_attached` is not in `available_outputs`.  
- **Attach Dictionary**: Apply `load_dictionary` to produce `dictionary_attached`.  
- **Validate Attachment**: Use `inspect` to confirm `dictionary_attached` is now available.  
- **Publish Worksheet**: Execute `publish` to submit the completed worksheet.  

## Cautions
- Assumes the account dictionary is already supplied with the base worksheet.  
- Requires exactly 2 work units (1 for `load_dictionary`, 1 for `publish`).  
- Avoid unnecessary expansions (e.g., `expand_account`) since they are irrelevant to the deliverable.  
- If `dictionary_attached` is already present, skip `load_dictionary` and proceed to `publish`.  

Current observations and environment feedback always override this skill.