# Source Posting Deliverable

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver one original posting per row with its period, store, source account, and signed amount by preserving `source_rows` and using required tools.

## Possible Strategies
1. **Preserve `source_rows`**: Avoid using `map_lines` to prevent overwriting `source_rows`.
2. **Use base worksheet**: Leverage `base_worksheet` and `account_expanded` as starting points.
3. **Publish directly**: If `source_rows` is present, publish without additional processing.

## Retrieved Lessons
- **dependency-r06-r20**: Preserve `source_rows` by avoiding tools like `map_lines` that overwrite it.
- **tool-output-publish**: Apply a tool (e.g., `expand_store`) and publish if the required output is present.
- **tool-based-output-publication**: Use a single tool to generate the required output and publish it.

## Execution Checklist
1. **Inspect worksheet**: Confirm `source_rows` is present in `available_outputs` (from `base_worksheet`).
2. **Check prerequisites**: Ensure `account_expanded` is available (from starting stock).
3. **Publish**: If `source_rows` is present, use `publish` to deliver the result. No additional tools are needed if `source_rows` is already valid.

## Cautions
- **Avoid `map_lines`**: Using `map_lines` replaces `source_rows` and causes publication failure.
- **Resource constraints**: Use only 1 release candidate and 2 work units.
- **Single-use processing**: Apply tools only if they are necessary and do not void prior steps.
- **Publication condition**: `publish` is successful only if `source_rows` is present in `available_outputs`.

Current observations and environment feedback always override this skill.