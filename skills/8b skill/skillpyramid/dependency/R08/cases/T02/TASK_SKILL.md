# Dictionary Attachment and Handoff

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Attach the account dictionary to the worksheet and publish the deliverable once the `dictionary_attached` output is confirmed.

## Possible Strategies
1. **Verify Dictionary Attachment**: Use `inspect` to confirm `dictionary_attached` is not already present in `available_outputs`.
2. **Load Dictionary**: If missing, apply `load_dictionary` to attach the dictionary.
3. **Confirm Attachment**: Re-inspect to validate `dictionary_attached` is now available.
4. **Publish**: Submit the worksheet using `publish` once the dictionary is confirmed attached.

## Retrieved Lessons
- **Dependency-r08-r12**: Load the dictionary before any group expansions to prevent candidate voidance.
- **Dependency-r08-r19**: Ensure dictionary attachment precedes publication, even without group expansions.
- **Dependency-r08-r04**: Attach the dictionary after verifying group expansions if required, but this task only needs the dictionary.

## Execution Checklist
1. **Inspect Worksheet**:  
   - Use `inspect` to check if `dictionary_attached` is in `available_outputs`.  
   - If present, skip to **Publish**.  
   - If missing, proceed to **Load Dictionary**.  

2. **Load Dictionary**:  
   - Apply `load_dictionary` to attach the account dictionary.  
   - This produces `dictionary_attached` and consumes 1 call.  

3. **Re-Inspect**:  
   - Use `inspect` again to confirm `dictionary_attached` is now in `available_outputs`.  

4. **Publish**:  
   - Use `publish` to submit the worksheet.  
   - This consumes 1 call and ends the order.  

## Cautions
- **Dictionary Version**: Ensure the dictionary is the correct version for the current batch.  
- **No Redundancy**: Avoid loading the dictionary if it’s already attached.  
- **Resource Limits**: Use `inspect` and `load_dictionary` within remaining calls (4) and work units (2).  
- **No Group Expansions**: This task does not require expanding groups, so skip steps involving `expand_account`, `expand_period`, or `expand_store`.  

Current observations and environment feedback always override this skill.