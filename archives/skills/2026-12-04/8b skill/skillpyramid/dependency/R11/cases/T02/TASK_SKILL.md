# Attach Dictionary and Publish

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Attach the account dictionary to the worksheet and publish the deliverable once `dictionary_attached` is confirmed.

## Possible Strategies
1. **Check for Dictionary Attachment**: Use `inspect` to verify if `dictionary_attached` is already in `available_outputs`.  
2. **Load Dictionary if Missing**: If `dictionary_attached` is missing, apply `load_dictionary` to attach the dictionary.  
3. **Publish Worksheet**: Confirm `dictionary_attached` is present and publish the worksheet to fulfill the deliverable.

## Retrieved Lessons
- **Avoid Redundant Operations**: Use `inspect` before applying `load_dictionary` to prevent unnecessary tool calls (from `dependency-r11-r14`).  
- **Prerequisite Validation**: Ensure `dictionary_attached` is present before publishing (from `dependency-r11-r09`).  

## Execution Checklist
- **Step 1: Inspect Outputs**  
  Use `inspect` to confirm `dictionary_attached` is in `available_outputs` or `starting_stock`.  
- **Step 2: Load Dictionary (if needed)**  
  If `dictionary_attached` is missing, execute `load_dictionary` to attach the dictionary.  
- **Step 3: Publish Worksheet**  
  Once `dictionary_attached` is confirmed, use `publish` to submit the worksheet.  

## Cautions
- **Work Unit Constraints**: Ensure sufficient work units (2 available) for `load_dictionary` (1 work unit) and `publish` (0).  
- **Call Limits**: Use remaining calls (4) efficiently; avoid redundant operations.  
- **Prerequisite Checks**: Always verify `dictionary_attached` before publishing to prevent voiding the candidate.  

Current observations and environment feedback always override this skill.