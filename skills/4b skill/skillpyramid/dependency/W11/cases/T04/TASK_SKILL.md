# Produce Shaped Joint

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate the `output:shape_joint` by directly executing the `shape_joint` tool when no prior processing is needed.

## Possible Strategies
- Execute the `shape_joint` tool directly on the supplied stock, as no prior operations are required.
- Submit via `finish_work_order` once the shaped joint output is confirmed.

## Retrieved Lessons
- **dependency-w11-r04**: The `shape_joint` tool can be applied directly to the supplied `activated_joint` (if available). However, in this case, no prior operations have been performed, so the raw stock is used directly.
- **sequential-product-delivery-pipeline**: Submission requires confirming the target output is present in `available_outputs`.

## Execution Checklist
1. **Check Resources**: Ensure sufficient work units (24 available, 1 required for `shape_joint`).
2. **Run Tool**: Execute `shape_joint` to produce `output:shape_joint`.
3. **Verify Output**: Confirm `output:shape_joint` is in `available_outputs`.
4. **Submit**: Use `finish_work_order` to finalize the deliverable.

## Cautions
- **No Prerequisites**: No prior operations are needed, but ensure the raw stock is available.
- **Single-Use Processing**: Repeating `shape_joint` after completion scrapes the workpiece.
- **Resource Management**: Monitor work units to avoid exceeding limits.