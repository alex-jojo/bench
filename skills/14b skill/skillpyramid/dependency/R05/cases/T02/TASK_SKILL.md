# Dictionary Attachment Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Data preparation for worksheet deliverables requiring the `dictionary_attached` output

## Possible Strategies
Identify the `load_dictionary` tool as the direct method to produce the required `dictionary_attached` output, verify prerequisites are met, and execute the operation

## Retrieved Lessons
- **dependency-r05-r04**: Dictionary Attachment Workflow (provides procedural context for attaching dictionaries)
- **dependency-r05-r12**: Dictionary Attachment Precondition (emphasizes verifying prerequisites for dictionary operations)

## Execution Checklist
1. Use `inspect` to check if `account_index` is present in available_outputs. If missing, run `index_accounts` to generate it (required prerequisite for dictionary attachment)
2. Apply `load_dictionary` to attach the account dictionary
3. Confirm `dictionary_attached` is present in available_outputs
4. Use `publish` to submit the worksheet when the required output is achieved

## Cautions
- Ensure no prior operations have already consumed the release_candidate or work_units needed for this task
- Avoid unnecessary expansions that might consume limited resources
- Verify the base_worksheet is properly initialized before attempting attachment
- If `account_index` is missing, it must be generated before `load_dictionary` can succeed

Current observations and environment feedback always override this skill.