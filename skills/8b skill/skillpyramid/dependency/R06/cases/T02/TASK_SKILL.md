# Attach Dictionary and Publish

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Attach the account dictionary to the worksheet and publish the deliverable once the required output is achieved.

## Possible Strategies
1. **Inspect** the worksheet to confirm `dictionary_attached` is missing (as per `initially_missing_outputs`).  
2. **Load the dictionary** using `load_dictionary` to generate `dictionary_attached`.  
3. **Publish** the worksheet immediately after attaching the dictionary, as it is the sole required output.  

## Retrieved Lessons
- **dependency-r06-r09**: `load_dictionary` must precede `publish` to satisfy the deliverable.  
- **dependency-r06-r10**: If `dictionary_attached` is missing, it must be explicitly loaded (no implicit attachment).  
- **dependency-r06-r04**: Avoid unnecessary expansions (e.g., `expand_account`) since the dictionary is the sole required output.  

## Execution Checklist
- **Check current outputs**: Use `inspect` to confirm `dictionary_attached` is not in `available_outputs`.  
- **Load dictionary**: Apply `load_dictionary` (costs 1 call, 1 work unit).  
- **Verify attachment**: Use `inspect` again to confirm `dictionary_attached` is now available.  
- **Publish**: Execute `publish` (costs 1 call, 0 work units) once `dictionary_attached` is confirmed.  

## Cautions
- **No intermediate steps**: Do not expand groups or map lines, as they are irrelevant to this deliverable.  
- **Work unit limits**: Ensure `load_dictionary` is performed before work units deplete.  
- **Single-output requirement**: Publishing fails if other outputs (e.g., `store_totals`) are unmet.  

Current observations and environment feedback always override this skill.