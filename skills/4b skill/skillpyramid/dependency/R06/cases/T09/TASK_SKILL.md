# Preserve Source Rows and Publish

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver one original posting per row with its period, store, source account, and signed amount by preserving `source_rows` and publishing it without overwriting.

## Possible Strategies
- **Preserve `source_rows`:** Avoid using `map_lines` which replaces `source_rows` with `mapped_rows`. Instead, rely on the base worksheet's `source_rows` if present.
- **Check Availability:** Confirm `source_rows` is in `available_outputs` before applying any processing.
- **Publish Directly:** If `source_rows` is valid, publish it immediately without additional steps.

## Retrieved Lessons
- **`source_rows` must be preserved:** Applying `map_lines` invalidates `source_rows`, leading to publication failure (dependency-r06-r20).
- **Tool-based publication:** Apply a tool (e.g., `map_lines`) and publish if the required output is present (tool-based-output-publication).

## Execution Checklist
1. **Inspect worksheet:** Use `inspect` to verify `source_rows` is in `available_outputs`.
2. **Publish if valid:** If `source_rows` is present and matches the required format, execute `publish`.
3. **Avoid overwriting:** Do not apply `map_lines` or other tools that replace `source_rows`.

## Cautions
- **Overwriting risk:** `map_lines` replaces `source_rows`; avoid it to prevent publication failure.
- **Missing `source_rows`:** If `source_rows` is not present, the task cannot be completed with the current tools.
- **Environment dependency:** The base worksheet must include `source_rows` for this skill to succeed.

Current observations and environment feedback always override this skill.