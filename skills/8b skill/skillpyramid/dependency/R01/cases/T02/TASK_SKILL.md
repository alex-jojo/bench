# Dictionary Attachment and Handoff

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Attach the account dictionary to the worksheet and publish it when the required output `dictionary_attached` is achieved.

## Possible Strategies
1. **Confirm Dictionary Status**: Use `inspect` to verify if `dictionary_attached` is already present in `available_outputs`.
2. **Load Dictionary**: Execute `load_dictionary` to attach the dictionary if it is missing.
3. **Publish**: Submit the worksheet for delivery once `dictionary_attached` is confirmed.

## Retrieved Lessons
- **Dependency-r01-r04**: Requires `load_dictionary` to produce `dictionary_attached`, which depends on `account_index` being present in `starting_stock`.
- **Dependency-r01-r18**: Ensures `account_expanded` is available before publication, which may be a prerequisite for `account_index`.
- **Dependency-r01-r20**: Demonstrates the sequence of expanding groups, loading dictionaries, and publishing.

## Execution Checklist
1. **Inspect Current State**: 
   - Use `inspect` to check if `dictionary_attached` is already in `available_outputs`.
   - Verify `account_index` is present in `starting_stock` (if required).
2. **Load Dictionary**: 
   - Execute `load_dictionary` to produce `dictionary_attached` from `account_index`.
3. **Publish**: 
   - Submit the worksheet using `publish` once `dictionary_attached` is confirmed in `available_outputs`.

## Cautions
- **Resource Constraints**: Ensure the remaining work units (2) are sufficient for the required steps. Loading the dictionary costs 1 work unit, and publishing costs 0.
- **Prerequisite Check**: If `account_index` is missing, additional steps (e.g., expanding the account group) may be required, but this could exceed the available work units.
- **Single Use**: `load_dictionary` must be executed exactly once per deliverable. Reapplying it would void the candidate.

Current observations and environment feedback always override this skill.