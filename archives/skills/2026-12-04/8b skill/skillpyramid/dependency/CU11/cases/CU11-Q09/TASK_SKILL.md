# Install Preview and Print Components for Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Preview and Print components to fulfill the workstation delivery target, leveraging existing Export readiness and verifying prerequisite availability.

## Possible Strategies
1. Confirm `preview_ready` and `print_ready` are missing from `available_outputs`
2. Install required components in any order since no explicit dependencies are documented for these outputs
3. Submit installation once all required outputs are confirmed

## Retrieved Lessons
- **Runtime Prerequisite Awareness**: Although `runtime_ready` is already in starting_stock, verify its presence before installing dependent components (from dependency-cu11-cu11-r01)
- **Sequential Installation Pattern**: Follow the verified installation sequence pattern from dependency-cu11-cu11-r13, installing components one at a time with verification
- **Prerequisite Validation**: Ensure no missing prerequisites for `preview_ready`/`print_ready` installation (from dependency-cu11-cu11-r10)

## Execution Checklist
- **Initial Verification**: Confirm `export_ready` is in `available_outputs` (already in starting_stock)
- **Component Installation**:
  - Use `install_preview` to install Preview component (produces `preview_ready`)
  - Use `install_print` to install Print component (produces `print_ready`)
- **Final Validation**: 
  - Inspect `available_outputs` to confirm `preview_ready` and `print_ready` are present
  - Ensure remaining work_units (11 available) are sufficient for installation (each installation consumes 1 unit)
- **Submission**: Execute `submit_installation` when all required outputs (`export_ready`, `preview_ready`, `print_ready`) are available

## Cautions
- **Prerequisite Check**: Even though `runtime_ready` is in starting_stock, verify it's present via inspection before installing dependent components
- **Work Unit Management**: Monitor remaining work_units (11 available) - installing 2 components will consume 2 units, leaving 9
- **No Overlap**: This skill strictly handles Preview/Print installation - do not install unrelated components like `font_ready` or `layout_ready`
- **Submission Condition**: Only submit when all required outputs are explicitly produced and no prerequisites are missing

Current observations and environment feedback always override this skill.