# Load Dictionary and Publish

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Attach the account dictionary to the worksheet and publish the deliverable once `dictionary_attached` is confirmed.

## Possible Strategies
1. Load the account dictionary using `load_dictionary` to generate `dictionary_attached`.
2. Verify `dictionary_attached` is available via `inspect`.
3. Publish the worksheet once the required output is achieved.

## Retrieved Lessons
- **load-dictionary-and-index-accounts**: Foundation for attaching the dictionary and ensuring prerequisites are met.
- **dependency-r02-r09**: Ensures `dictionary_attached` is produced before publication, avoiding redundant operations.

## Execution Checklist
- **Load Dictionary**: Apply `load_dictionary` to attach the account dictionary.  
- **Verify Attachment**: Use `inspect` to confirm `dictionary_attached` appears in `available_outputs`.  
- **Publish**: Apply `publish` to submit the worksheet with the attached dictionary.  

## Cautions
- Ensure `load_dictionary` is called before any expansions or mappings.  
- Confirm `dictionary_attached` is the only required output before publishing.  
- Monitor work unit consumption: `load_dictionary` uses 1 work unit, and `publish` uses 0.  
- Avoid redundant operations like reapplying `load_dictionary` if `dictionary_attached` is already present.  

Current observations and environment feedback always override this skill.