# Dictionary Attachment Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Attach the account dictionary to the worksheet batch and submit the worksheet for delivery when `dictionary_attached` is the sole required output.

## Possible Strategies
1. **Verify Dictionary Status**: Use `inspect` to confirm `dictionary_attached` is missing from `available_outputs`.
2. **Load Dictionary**: Execute `load_dictionary` to attach the dictionary, ensuring it is the only required output.
3. **Finalize Submission**: Publish the worksheet once `dictionary_attached` appears in `available_outputs`.

## Retrieved Lessons
- **Avoid Redundancy**: If `dictionary_attached` is already present (from starting stock or prior steps), skip loading to prevent irreversible failures (dependency-r10-r14).
- **Direct Attachment**: Loading the dictionary directly (`load_dictionary`) suffices when no grouping or mapping operations (e.g., `expand_account`, `map_lines`) are needed (dependency-r10-r09).
- **Irreversible Publication**: Publication ends the order; ensure all prerequisites (e.g., `base_worksheet`) are met before finalizing (dependency-r10-r03).

## Execution Checklist
- **Confirm Dictionary Absence**:  
  `inspect` → Verify `dictionary_attached` is not in `available_outputs`.  
- **Load Dictionary**:  
  `load_dictionary` → Attach the dictionary (costs 1 call, 0 work units).  
- **Validate Attachment**:  
  `inspect` → Confirm `dictionary_attached` is now in `available_outputs`.  
- **Publish Worksheet**:  
  `publish` → Submit the worksheet if `dictionary_attached` is present and resources permit (remaining calls ≥ 1).  

## Cautions
- **Resource Limits**: Ensure `remaining_calls` ≥ 1 and `work_units` ≥ 0 before loading.  
- **No Group Expansions**: Avoid `expand_account` or other expansions unless explicitly required by the target output.  
- **Single Use**: Once published, the order ends; no further operations are allowed.  

Current observations and environment feedback always override this skill.