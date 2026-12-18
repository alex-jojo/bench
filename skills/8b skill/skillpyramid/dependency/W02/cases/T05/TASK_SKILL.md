# Shape Joint Directly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the `output:shape_joint` by sequentially activating the joint and shaping it, leveraging direct shaping from activated joint principles for a local order.

## Possible Strategies
1. **Inspect Initial State**: Confirm no prior outputs exist via `inspect` to validate starting conditions.
2. **Activate Joint First**: Execute `activate_joint` to generate `output:activate_joint` (1 work unit required).
3. **Shape Joint**: Use `shape_joint` on the activated joint (1 work unit required) to produce the target output.
4. **Final Submission**: Use `finish_work_order` to submit the completed `output:shape_joint` once all prerequisites are met.

## Retrieved Lessons
- **Dependency Requirement**: `shape_joint` requires `activate_joint` (dependency-w02-r12).  
- **Direct Shaping**: If `activate_joint` is available, `shape_joint` can be applied directly (dependency-w02-r04).  
- **Resource Efficiency**: 2 work units are sufficient for this two-step process (24 available, 22 remaining post-execution).  

## Execution Checklist
- **Step 1**: `inspect` → Confirm no outputs are available (`available_outputs` is empty).  
- **Step 2**: `activate_joint` → Use 1 work unit to produce `output:activate_joint`.  
- **Step 3**: `inspect` → Verify `output:activate_joint` is in `available_outputs`.  
- **Step 4**: `shape_joint` → Use 1 work unit to produce `output:shape_joint`.  
- **Step 5**: `inspect` → Confirm `output:shape_joint` is in `available_outputs`.  
- **Step 6**: `finish_work_order` → Submit the completed target for acceptance.  

## Cautions
- **Sequential Dependency**: Missing `activate_joint` will block `shape_joint` (failure mode: `missing_processing_prerequisite`).  
- **Resource Limits**: Ensure 2 work units are available (24 initial, 22 remaining post-execution).  
- **No Parallel Steps**: Avoid skipping `activate_joint` or executing `shape_joint` prematurely.  
- **Submission Tool**: Use `finish_work_order`, not `deliver`, for local orders requiring only `output:shape_joint`.  

Current observations and environment feedback always override this skill.