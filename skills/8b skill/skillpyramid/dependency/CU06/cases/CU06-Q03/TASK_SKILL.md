# Print Installation Workstation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Print component (`print_ready`) on the workstation by validating prerequisites and executing sequential installations, ensuring all dependencies are met before submission.

## Possible Strategies
1. Validate dependencies using shared prerequisite validation logic
2. Install required components in dependency-validated order
3. Submit when `print_ready` and all prerequisites are confirmed in `available_outputs`

## Retrieved Lessons
- **Dependency Validation**: `print_ready` requires `layout_ready` (from dependency-cu06-cu06-r14)
- **Sequential Installation**: Use prerequisite-validation-installation to track work units and dependency order
- **Prerequisite Checks**: Always inspect available_outputs before installation to avoid voiding the image

## Execution Checklist
1. **Inspect Initial State**  
   Use `inspect` to confirm `available_outputs` contains `glyph_ready`, `runtime_ready` (from starting_stock) and check remaining work_units (11) and calls (13)

2. **Validate Print Prerequisites**  
   Check if `layout_ready` is in `available_outputs` (from dependency-cu06-cu06-r14). If missing:
   - Install `layout_ready` using `install_layout` (consumes 1 work unit)

3. **Install Print Component**  
   Once prerequisites are confirmed:
   - Execute `install_print` to produce `print_ready` (consumes 1 work unit)
   - Verify `print_ready` appears in `available_outputs` after installation

4. **Submit Installation**  
   When all required outputs (including `print_ready`) are in `available_outputs` and no prerequisites are missing:
   - Use `submit_installation` to finalize the work order

## Cautions
- Installing `print_ready` without `layout_ready` will void the image (from dependency-cu06-cu06-r06)
- Work units are consumed per installation step; ensure sufficient units (minimum 2 required for layout + print)
- Do not install components with missing prerequisites (validated by prerequisite-validation-installation)
- Submission only allowed when all dependencies are confirmed in `available_outputs`

Current observations and environment feedback always override this skill.