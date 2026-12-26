# Dictionary Attachment Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Worksheet preparation to attach account dictionaries when the required output is dictionary_attached

## Possible Strategies
Directly apply load_dictionary tool since no prerequisites are indicated in the initial observation. The base_worksheet is already present in starting_stock.

## Retrieved Lessons
- From dependency-r02-r04: When dictionary attachment is the target, load_dictionary can be applied directly without needing prior expansions or indexing steps
- From hierarchical-data-materialization-workflow: Dictionary attachment is a standalone operation that doesn't require nested group expansions

## Execution Checklist
1. Verify base_worksheet is present in starting_stock (already confirmed in initial observation)
2. Execute load_dictionary tool to produce dictionary_attached output
3. Confirm dictionary_attached appears in available_outputs
4. Use inspect tool if needed to verify output availability

## Cautions
- Do not perform unnecessary expansions (expand_account, expand_period) since they are not prerequisites for dictionary attachment
- Ensure only one call is used for load_dictionary to preserve remaining_calls
- Verify base_worksheet is present before attempting dictionary attachment
- Publication can only occur after dictionary_attached is confirmed in available_outputs

Current observations and environment feedback always override this skill.