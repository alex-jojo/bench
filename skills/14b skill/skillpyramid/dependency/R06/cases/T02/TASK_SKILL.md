# Dictionary Handoff Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Worksheet-handoff task to produce dictionary_attached output by attaching the account dictionary

## Possible Strategies
Directly apply load_dictionary tool since it is the only operation that produces the required dictionary_attached output, following the data preparation workflow pattern

## Retrieved Lessons
- data-preparation-output-workflow: Confirms load_dictionary is the correct tool for attaching account dictionaries when required
- dependency-r06-r01: Shows account expansion is sometimes needed but not required for dictionary attachment
- dependency-r06-r04: Demonstrates that dictionary attachment is a prerequisite for some indexing operations but not always required

## Execution Checklist
1. Confirm base_worksheet is present in starting_stock (already verified in initial observation)
2. Apply load_dictionary tool to attach account dictionary (only operation that produces dictionary_attached)
3. Verify dictionary_attached appears in available_outputs
4. Use publish tool when deliverable is complete

## Cautions
- Ensure base_worksheet is available before attempting attachment (already confirmed in initial observation)
- load_dictionary is single-use and voids the candidate if applied twice (only needed once here)
- Verify work_units are sufficient for the operation (2 work units available, 1 needed for load_dictionary)

Current observations and environment feedback always override this skill.