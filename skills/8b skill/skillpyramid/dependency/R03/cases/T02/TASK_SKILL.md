# Attach Dictionary and Publish

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Attach the account dictionary to the worksheet and publish the deliverable `dictionary_attached` once it is available.

## Possible Strategies
1. Inspect the worksheet to confirm `dictionary_attached` is missing from `available_outputs`.
2. Load the account dictionary using `load_dictionary` to generate `dictionary_attached`.
3. Verify `dictionary_attached` is now available in `available_outputs`.
4. Publish the worksheet to submit the deliverable.

## Retrieved Lessons
- **dependency-r03-r09**: Load the dictionary directly if `dictionary_attached` is the sole required output. Group expansion is unnecessary here.
- **expand-group**: Not required as the task does not involve expanding groups (e.g., `store_expanded`, `account_expanded`).
- **dependency-r03-r20**: Prioritize checking output availability before proceeding. Confirm `dictionary_attached` is generated before publishing.

## Execution Checklist
- **Inspect**: Check `available_outputs` to confirm `dictionary_attached` is missing.
- **Load Dictionary**: Execute `load_dictionary` to attach the dictionary and produce `dictionary_attached`.
- **Verify**: Ensure `dictionary_attached` appears in `available_outputs` after loading.
- **Publish**: Submit the worksheet using `publish` once the deliverable is confirmed.

## Cautions
- Assumes the dictionary file is already included in the base worksheet or accessible via the supplier's batch.
- Avoid redundant operations: If `dictionary_attached` is already present, publishing can proceed immediately.
- Use `inspect` before loading to prevent unnecessary tool calls and conserve work units.
- Ensure sufficient work units remain (minimum 1) to execute `load_dictionary` and `publish`.

Current observations and environment feedback always override this skill.