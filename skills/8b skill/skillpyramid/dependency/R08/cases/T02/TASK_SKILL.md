# Attach Dictionary and Publish

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Attach the account dictionary to the worksheet and publish the deliverable once the `dictionary_attached` output is confirmed.

## Possible Strategies
1. **Load Dictionary**: Use `load_dictionary` to attach the account dictionary to the worksheet.
2. **Inspect Worksheet**: Verify `dictionary_attached` is available in `available_outputs`.
3. **Publish**: Submit the worksheet for delivery once prerequisites are met.

## Retrieved Lessons
- **Dictionary Precedence**: `load_dictionary` must occur before any mapping operations (e.g., `map_lines`), though mapping is not required here.  
- **Single-Use Constraints**: Reusing `load_dictionary` or other tools after completion voids the candidate.  
- **Prerequisite Validation**: Ensure `base_worksheet` is present before loading the dictionary.  

## Execution Checklist
1. **Load Dictionary**  
   - **Action**: `load_dictionary`  
   - **Purpose**: Attach the account dictionary to the worksheet.  
   - **Output**: `dictionary_attached` must appear in `available_outputs`.  
   - **Work Units**: 1 (costs 1 work unit).  

2. **Inspect Worksheet**  
   - **Action**: `inspect`  
   - **Purpose**: Confirm `dictionary_attached` is present in `available_outputs`.  
   - **Output**: Validate the presence of `dictionary_attached` before proceeding.  

3. **Publish**  
   - **Action**: `publish`  
   - **Purpose**: Submit the worksheet as the final deliverable.  
   - **Condition**: Only valid if `dictionary_attached` is confirmed.  

## Cautions
- **Work Unit Limit**: Only 2 work units are available. Ensure efficient use (e.g., avoid redundant steps).  
- **Base Worksheet Dependency**: Assumes `base_worksheet` is already available from starting_stock.  
- **Irreversible Failure**: If `load_dictionary` fails, the candidate is voided, and the order must restart.  
- **No Mapping Required**: This workflow bypasses `map_lines` and `aggregate` since the target only requires `dictionary_attached`.  

Current observations and environment feedback always override this skill.