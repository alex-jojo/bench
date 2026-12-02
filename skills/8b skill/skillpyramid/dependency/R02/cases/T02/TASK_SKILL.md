# Attach Dictionary and Publish

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Attach the account dictionary to the worksheet and publish the deliverable, ensuring the `dictionary_attached` output is present.

## Possible Strategies
1. Check if `dictionary_attached` is already available in `available_outputs` using `inspect`.
2. If missing, execute `load_dictionary` to attach the dictionary.
3. Verify `dictionary_attached` is now available.
4. Call `publish` to submit the worksheet as the deliverable.

## Retrieved Lessons
- **Avoid Redundancy**: Use `dependency-r02-r14` to skip `load_dictionary` if the dictionary is already in `starting_stock`.  
- **Prerequisite Enforcement**: Follow `dependency-r02-r12` to ensure `load_dictionary` precedes any account-indexing steps, though not required here.  
- **Single-Use Processing**: Avoid reapplying `load_dictionary` after it has been executed.  

## Execution Checklist
- **Check Availability**: Use `inspect` to confirm `dictionary_attached` is not already in `available_outputs`.  
- **Load Dictionary**: If missing, call `load_dictionary` to attach the dictionary.  
- **Verify Completion**: Confirm `dictionary_attached` appears in `available_outputs` after `load_dictionary`.  
- **Publish**: Execute `publish` to finalize the deliverable, ensuring no prerequisites are missing.  

## Cautions
- **Irreversible Failure**: If `load_dictionary` fails or `dictionary_attached` is missing after the call, the candidate is voided.  
- **No Redundant Calls**: Do not call `load_dictionary` if the dictionary is already attached.  
- **Work Unit Limits**: Ensure sufficient work units remain for `load_dictionary` and `publish` (minimum 2 calls).  

Current observations and environment feedback always override this skill.