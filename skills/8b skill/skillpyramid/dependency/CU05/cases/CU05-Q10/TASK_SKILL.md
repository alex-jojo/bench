# Preview Installation Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Preview component to produce `preview_ready` when all prerequisites (runtime_ready, layout_ready) are already present in starting_stock, then submit the completed workstation.

## Possible Strategies
1. Confirm `preview_ready` is not already available via inspection
2. Install Preview component using `install_preview` tool
3. Submit the completed workstation with `preview_ready`

## Retrieved Lessons
- **Runtime Prerequisite**: `preview_ready` requires `runtime_ready` (already present in starting_stock)
- **Layout Dependency**: `layout_ready` is available in starting_stock, which may be a prerequisite for Preview
- **Single-Use Constraint**: Installing Preview when prerequisites are missing voids the image

## Execution Checklist
- **Step 1**: Use `inspect` to verify `preview_ready` is not in `available_outputs`  
- **Step 2**: Execute `install_preview` to produce `preview_ready` (consumes 1 work unit)  
- **Step 3**: Use `submit_installation` to finalize the workstation with `preview_ready`  

## Cautions
- Ensure no hidden dependencies exist beyond explicitly listed starting_stock components
- Verify `layout_ready` and `runtime_ready` are present before installing Preview
- Monitor remaining work units (11 available, 1 consumed by installation)
- Submission ends the order, so confirm all required outputs are ready before final step

Current observations and environment feedback always override this skill.