# Install Export and Preview Components

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export and Preview components to meet the required outputs, ensuring they are ready for submission.

## Possible Strategies
1. **Check Current State**: Use `inspect` to verify if Export and Preview are already ready.
2. **Install Missing Components**: Install Export first if not ready, then Preview if not ready.
3. **Submit**: Finalize the task by submitting the workstation once both components are ready.

## Retrieved Lessons
- **Dependency Resolution**: Ensure components are installed in an order that satisfies any implicit dependencies (e.g., Export may need prior components, but no explicit dependencies are stated here).
- **Single-Use Installation**: Install components only when unready to avoid voiding the image.
- **Ordering**: Install Export first, then Preview, as per the task's required outputs.

## Execution Checklist
1. **Inspect Current State**: 
   - Use `inspect` to confirm `export_ready` and `preview_ready` are not already present.
2. **Install Export**: 
   - If `export_ready` is not present, execute `install_export`.
3. **Install Preview**: 
   - If `preview_ready` is not present, execute `install_preview`.
4. **Verify Readiness**: 
   - Confirm both `export_ready` and `preview_ready` are in `available_outputs`.
5. **Submit**: 
   - Execute `submit_installation` when both outputs are confirmed ready.

## Cautions
- **Do Not Install Ready Components**: Installing a component that is already ready voids the image. The starting stock confirms Export and Preview are missing.
- **Check Dependencies**: If Preview requires additional components (e.g., `layout_ready`), they must be installed first. However, no explicit dependencies are stated in this task.
- **Work Unit Management**: Ensure sufficient work units are available for installations. The task has 11 work units, which is sufficient for two installations.
- **Submission Timing**: Submit only when both required outputs are confirmed ready to avoid voiding the image.

Current observations and environment feedback always override this skill.