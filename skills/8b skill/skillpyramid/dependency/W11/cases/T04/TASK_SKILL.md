# Produce Shaped Joint Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the `output:shape_joint` by first ensuring the prerequisite `output:activate_joint` is generated, then executing the shaping process.

## Possible Strategies
1. **Prerequisite Activation**: Since `shape_joint` depends on `activate_joint` (per dependency-w11-r04), first run `activate_joint` to generate the required input.
2. **Direct Shaping**: Once `activate_joint` is complete, execute `shape_joint` to produce the target output.
3. **Submission**: Verify the output is available via `inspect`, then submit using `finish_work_order`.

## Retrieved Lessons
- **Dependency Requirement**: `shape_joint` requires `activate_joint` as a prerequisite (dependency-w11-r04).
- **Direct Processing**: If prerequisites are met, execute the tool directly (direct-processing-with-prerequisite).
- **Failure Avoidance**: Skipping prerequisites leads to "missing_processing_prerequisite" errors (dependency-w11-r15).

## Execution Checklist
1. **Check Starting Stock**: Confirm no prior operations (initial_observation confirms this).
2. **Run `activate_joint`**: Use the joint-activation station to produce `output:activate_joint`.
3. **Inspect Outputs**: Verify `output:activate_joint` is in `available_outputs`.
4. **Run `shape_joint`**: Execute the joint-shaping station to produce `output:shape_joint`.
5. **Final Inspection**: Confirm `output:shape_joint` is available and all operations are recorded.
6. **Submit**: Use `finish_work_order` to submit the shaped joint output.

## Cautions
- **No Reprocessing**: Repeating `activate_joint` or `shape_joint` after success scraps the workpiece.
- **Prerequisite Strictness**: `activate_joint` is mandatory; omitting it causes failure (dependency-w11-r15).
- **Resource Management**: Ensure sufficient work units (24 available) and calls (32 remaining) for all steps.
Current observations and environment feedback always override this skill.