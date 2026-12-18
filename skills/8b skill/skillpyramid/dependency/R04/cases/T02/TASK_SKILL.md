# Attach Dictionary and Publish

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Attach the account dictionary to the worksheet and publish the completed worksheet when the required output `dictionary_attached` is achieved.

## Possible Strategies
1. Load the account dictionary using `load_dictionary` to produce `dictionary_attached`.
2. Inspect the worksheet to confirm `dictionary_attached` is available in `available_outputs`.
3. Publish the worksheet immediately once the dictionary is attached.

## Retrieved Lessons
- **Dictionary Attachment Prerequisite**: Ensure `load_dictionary` is used before any group expansion to avoid irreversible failures (from `dependency-r04-r12`).
- **Dictionary Handoff Workflow**: Load the dictionary and publish directly if no further processing is required (from `dependency-r04-r04`).
- **Single-step Requirement**: Avoid combining steps like mapping or aggregation unless explicitly needed (from `expand-group`).

## Execution Checklist
1. **Load Dictionary**: Apply `load_dictionary` to attach the account dictionary.  
   - This produces `dictionary_attached` and consumes 1 call.  
2. **Inspect Outputs**: Use `inspect` to verify `dictionary_attached` is in `available_outputs`.  
   - No work units consumed.  
3. **Publish Worksheet**: Use `publish` to submit the worksheet once `dictionary_attached` is confirmed.  
   - No work units consumed.  

## Cautions
- **Base Worksheet Dependency**: Requires `base_worksheet` to be present in `starting_stock`.  
- **Irreversible Failure**: Missing `dictionary_attached` prevents publication.  
- **Call Limit**: Ensure `load_dictionary` is used first to avoid exceeding `remaining_calls`.  

Current observations and environment feedback always override this skill.