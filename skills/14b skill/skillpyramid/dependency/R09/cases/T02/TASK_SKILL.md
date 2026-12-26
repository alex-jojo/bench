# Dictionary Attachment for Batch Handoff

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Attach the account dictionary to the worksheet as the sole required deliverable for batch handoff tasks.

## Possible Strategies
Directly apply the `load_dictionary` tool to attach the dictionary if it is missing, then publish the worksheet once the required output is available.

## Retrieved Lessons
- **group-expansion-for-key-materialization**: Avoid unnecessary group expansion operations when the deliverable does not require materialized group keys (e.g., `account_expanded`).
- **dependency-r09-r04**: Confirmed that `load_dictionary` is sufficient to produce `dictionary_attached` when it is explicitly required by the work order.
- **dependency-r09-r19**: Emphasized that `dictionary_attached` must be present before attempting publication, even if other outputs like `account_expanded` are available.

## Execution Checklist
1. **Confirm absence of `dictionary_attached`**: Use `inspect` to verify that `dictionary_attached` is not already in `available_outputs`.
2. **Apply `load_dictionary`**: Execute the `load_dictionary` tool to attach the account dictionary to the worksheet. This produces `dictionary_attached` as required.
3. **Publish the worksheet**: Use the `publish` tool to submit the worksheet once `dictionary_attached` is present in `available_outputs`.

## Cautions
- Do not apply expansion tools (`expand_account`, `expand_store`, etc.) unless explicitly required by the deliverable, as they consume work units and calls unnecessarily.
- Ensure that `load_dictionary` is only used when the account dictionary is explicitly required by the work order (as in this case).
- Verify that `dictionary_attached` is present in `available_outputs` before calling `publish`, as the system will reject publication otherwise.

Current observations and environment feedback always override this skill.