# Attach Dictionary and Publish

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Attach the account dictionary to the worksheet and publish the deliverable once the `dictionary_attached` output is confirmed.

## Possible Strategies
1. Load the account dictionary using `load_dictionary` to produce the required output.
2. Inspect the worksheet to verify `dictionary_attached` is available.
3. Publish the worksheet once the deliverable is met.

## Retrieved Lessons
- **Dependency-r09-r13**: Confirm the dictionary is not already attached before loading it.
- **Dependency-r09-r04**: Load the dictionary after ensuring the base worksheet is available and group expansions are complete if required.
- **Dependency-r09-r05**: Use `load_dictionary` as the foundational step for dictionary attachment.

## Execution Checklist
1. **Check for `dictionary_attached`**: Use `inspect` to confirm the output is missing.  
2. **Load dictionary**: Execute `load_dictionary` to attach the account dictionary.  
3. **Verify attachment**: Use `inspect` again to confirm `dictionary_attached` is now available.  
4. **Publish**: Call `publish` to submit the worksheet with the attached dictionary.  

## Cautions
- Assumes `dictionary_attached` is the sole required output; verify no additional steps (e.g., group expansions) are needed.  
- Fails if `load_dictionary` is already applied or if `dictionary_attached` is missing after the operation.  
- Requires `base_worksheet` to be present as a prerequisite.  
Current observations and environment feedback always override this skill.