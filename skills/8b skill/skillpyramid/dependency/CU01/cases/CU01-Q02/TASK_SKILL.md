# Export Installation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the `export_ready` component on the workstation image, ensuring all prerequisites are met before submission.

## Possible Strategies
1. Verify runtime readiness via inspection (already confirmed in starting_stock)
2. Check for required dependencies (layout_ready and text_ready)
3. Install missing dependencies (layout_ready if not present)
4. Install Export component
5. Submit completed installation

## Retrieved Lessons
- **Runtime Prerequisite**: Confirm `runtime_ready` is available from starting_stock (no additional installation needed)
- **Dependency Chain**: Export requires `layout_ready` and `text_ready` (text_ready is already present)
- **Single-use Installation**: Avoid reinstalling components to prevent image voidance
- **Work Unit Management**: Consume 1 work unit per installation, with 11 available units

## Execution Checklist
1. **Inspect Initial State**: 
   - Verify `runtime_ready` is in available_outputs (confirmed in starting_stock)
   - Check if `layout_ready` is present via `inspect`
   - Confirm `text_ready` is available (already present in starting_stock)

2. **Install Missing Dependencies**:
   - If `layout_ready` is not in available_outputs:
     - Execute `install_layout` to produce `layout_ready`
     - Verify `layout_ready` is in available_outputs via `inspect`

3. **Install Export Component**:
   - Execute `install_export` to produce `export_ready`
   - Confirm `export_ready` is in available_outputs via `inspect`

4. **Submit Installation**:
   - Execute `submit_installation` when all required outputs (`export_ready`) are confirmed

## Cautions
- **Missing Prerequisites**: Installing Export without `layout_ready` will void the image
- **Work Unit Limits**: Ensure sufficient work units (11 available, 2 required for layout + export)
- **Single-use Constraint**: Do not reinstall components already in available_outputs
- **Order Dependency**: Layout installation must complete before Export installation
- **Submission Requirement**: Only submit when all requested outputs (`export_ready`) are confirmed ready

Current observations and environment feedback always override this skill.