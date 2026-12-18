# Dictionary Attachment Handoff Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Attach the account dictionary to the worksheet and publish the deliverable when the `dictionary_attached` output is achieved.

## Possible Strategies
1. Inspect the worksheet to confirm `dictionary_attached` is missing
2. Load the account dictionary using `load_dictionary` to produce `dictionary_attached`
3. Verify the dictionary is now attached via inspection
4. Publish the worksheet once the required output is confirmed

## Retrieved Lessons
- **Avoid redundant dictionary loading** (from dependency-r11-r14): Check if `dictionary_attached` exists before calling `load_dictionary`
- **Direct publication** (from dependency-r11-r04): Publish immediately after confirming `dictionary_attached` is present
- **No group expansion needed** (from dependency-r11-r09): The deliverable only requires dictionary attachment, not group expansions

## Execution Checklist
1. **Inspect Initial State**: Use `inspect` to confirm `dictionary_attached` is not in `available_outputs`  
   - Expected: `dictionary_attached` should be in `initially_missing_outputs`

2. **Load Dictionary**: Execute `load_dictionary` to attach the account dictionary  
   - Produces: `dictionary_attached`  
   - Cost: 1 call, 1 work unit  

3. **Verify Attachment**: Use `inspect` again to confirm `dictionary_attached` is now present  
   - Success criteria: `dictionary_attached` appears in `available_outputs`  

4. **Publish Worksheet**: Execute `publish` to submit the completed worksheet  
   - Cost: 1 call  
   - Final check: Ensure `dictionary_attached` is the only required output met  

## Cautions
- **No group expansions**: This workflow does not require `expand_account`, `expand_store`, or `expand_period`  
- **Single-use processing**: `load_dictionary` can only be applied once; repeated calls will void the candidate  
- **Work unit management**: With 2 work units available, this workflow uses 1 unit for `load_dictionary` and leaves 1 unit for potential verification steps  

Current observations and environment feedback always override this skill.