# Shape Joint Production

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate the `output:shape_joint` by executing the joint-shaping process and submit the result via `finish_work_order`.

## Possible Strategies
1. Directly use the `shape_joint` tool to produce the required output since no prior processing exists.
2. Verify that `shape_joint` is the correct tool for this task, as it directly generates the target output.

## Retrieved Lessons
- **product-assembly-process**: Confirms that `shape_joint` is a valid step in the sequence for producing the shaped joint.
- **dependency-w06-r04**: Explicitly states that `shape_joint` produces `output:shape_joint` when applied to `output:activate_joint` (pre-supplied).

## Execution Checklist
- **Run `shape_joint`**: Execute the joint-shaping station to generate `output:shape_joint`.
- **Submit via `finish_work_order`**: Confirm the output is available and submit the work order.

## Cautions
- Ensure no prerequisites are missing; the starting stock has no prior processing, so `shape_joint` is directly applicable.
- Verify that `shape_joint` is the correct tool for this task, as no other tool produces the shaped joint output.
- If `shape_joint` fails, recheck the starting stock and tool requirements, but no prerequisites are missing here.