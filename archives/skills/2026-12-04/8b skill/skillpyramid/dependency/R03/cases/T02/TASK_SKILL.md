# Dictionary Handoff Worksheet

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Attach the correct account dictionary to the worksheet and prepare it for submission when the dictionary is not already present in the starting stock.

## Possible Strategies
1. Expand the account group to enable dictionary attachment using `expand_account`.
2. Load the supplied account dictionary using `load_dictionary` if not already present.
3. Verify dictionary attachment status via `inspect`.
4. Publish the worksheet once `dictionary_attached` is confirmed.

## Retrieved Lessons
- **expand-account**: Prerequisite for dictionary attachment; ensures account-level data is exposed.
- **dependency-r03-r09**: Validates dictionary attachment via account expansion and load_dictionary sequence.
- **dependency-r03-r14**: Prevents redundant dictionary loading by checking `dictionary_attached` presence.

## Execution Checklist
- **Check Initial State**: Confirm `dictionary_attached` is not in `available_outputs` (initially missing per task).
- **Expand Account**: Apply `expand_account` to generate `account_expanded` (required for dictionary attachment).
- **Load Dictionary**: Use `load_dictionary` to attach the dictionary, producing `dictionary_attached`.
- **Inspect Outputs**: Use `inspect` to verify `dictionary_attached` is now available in `available_outputs`.
- **Publish Worksheet**: Execute `publish` to submit the worksheet once validation is complete.

## Cautions
- **Redundancy Check**: If `dictionary_attached` is already present in `starting_stock`, loading it again voids the worksheet. Skip `load_dictionary` in this case.
- **Prerequisite Dependency**: `expand_account` must succeed before `load_dictionary` to avoid voiding the candidate.
- **Resource Limits**: Ensure remaining calls and work units are sufficient (4 calls and 2 work units available).
Current observations and environment feedback always override this skill.