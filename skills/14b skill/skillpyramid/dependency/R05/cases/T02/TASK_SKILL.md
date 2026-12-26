# Dictionary Handoff Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Worksheet preparation to deliver dictionary_attached output by attaching the account dictionary.

## Possible Strategies
Directly apply load_dictionary tool when the target deliverable is dictionary_attached and no prior mapping or aggregation is required, as supported by dependency-r05-r04 and dependency-r05-r19.

## Retrieved Lessons
- From **group-expansion-key-materialization**: When deliverable explicitly requires dictionary_attached, expansion operations are unnecessary.
- From **dependency-r05-r04**: load_dictionary produces dictionary_attached directly when prerequisites are met.
- From **dependency-r05-r19**: dictionary_attachment requires explicit application of load_dictionary tool.

## Execution Checklist
1. Verify worksheet contains base_worksheet from starting_stock
2. Confirm dictionary_attached is not already present in available_outputs
3. Execute load_dictionary to produce required output
4. Publish worksheet when dictionary is successfully attached

## Cautions
- Avoid unnecessary expansion operations since they are not required for this specific dictionary attachment target.
- Ensure load_dictionary is executed only when dictionary_attached is explicitly missing from available_outputs.
- If account_index is missing, consider dependencies from dependency-r05-r12 which may require index_accounts before load_dictionary.

Current observations and environment feedback always override this skill.