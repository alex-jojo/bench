# Load Account Dictionary for Batch Processing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Attach the required account dictionary to the worksheet to fulfill the batch processing task.

## Possible Strategies
1. Check if the account dictionary is already attached (look for "dictionary_attached" in available_outputs).
2. If not attached, use the `load_dictionary` tool to attach the supplier's account dictionary.
3. Verify that the dictionary is correctly attached and no redundant operations are performed.

## Retrieved Lessons
- **load_dictionary**: Directly attaches the account dictionary to the workbook, producing "dictionary_attached".
- **dependency-r09-r15**: Confirmed that `load_dictionary` is a prerequisite for tools like `map_lines`, but not required here as the target is simply attaching the dictionary.

## Execution Checklist
- **Check**: Is "dictionary_attached" present in available_outputs?  
  - If yes: No action needed. Worksheet is ready for publication.  
  - If no: Apply `load_dictionary` to attach the account dictionary.  
- **Verify**: After applying `load_dictionary`, confirm "dictionary_attached" is in available_outputs.  
- **Publish**: Once the dictionary is attached, use `publish` to submit the worksheet for the deliverable.

## Cautions
- Ensure the correct account dictionary is used to avoid misalignment with the supplier's batch.  
- Avoid redundant operations (e.g., reapplying `load_dictionary` after it has been successfully used).  
- If "dictionary_attached" is already present, do not attempt to re-apply `load_dictionary` as it would void the candidate.  

Current observations and environment feedback always override this skill.