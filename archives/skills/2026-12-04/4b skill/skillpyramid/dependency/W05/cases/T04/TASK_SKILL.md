# Shape Joint Production

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the `output:shape_joint` by executing the `shape_joint` tool and submitting the completed product using `finish_work_order`.

## Possible Strategies
1. Directly apply the `shape_joint` tool since it is the only operation that produces the required output.
2. Verify that the prerequisite `output:activate_joint` is available in the starting stock.
3. Submit the product via `finish_work_order` once the output is generated.

## Retrieved Lessons
- The `shape_joint` tool requires `output:activate_joint` (confirmed via starting stock).
- The `shape_joint` tool is directly actionable in the current action space.
- The `finish_work_order` tool is the correct submission method for this target.

## Execution Checklist
1. Confirm `output:activate_joint` is available in the starting stock.
2. Execute `shape_joint` to generate `output:shape_joint`.
3. Submit the product using `finish_work_order`.

## Cautions
- Ensure no prior operations are required (starting stock includes all prerequisites).
- Verify sufficient work units (24 available, single-use processing required).
- Do not attempt redundant operations (e.g., `treat_core` or `form_core`) as they are irrelevant to this target.