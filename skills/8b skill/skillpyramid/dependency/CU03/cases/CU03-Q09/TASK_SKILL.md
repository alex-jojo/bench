# Export, Preview, and Print Installation Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Installs the Export, Preview, and Print components to meet the workstation requirements and submits the work order when all required outputs are achieved.

## Possible Strategies
1. Validate existing components using `inspect` to confirm `export_ready` is available from starting_stock
2. Install `preview_ready` using prerequisite validation
3. Install `print_ready` using prerequisite validation
4. Submit installation when all required outputs are confirmed

## Retrieved Lessons
- **Prerequisite Validation**: Use `component-installation-prerequisite-validation` before installing any component to avoid irreversible failures
- **Single-Use Rule**: Installing components with missing prerequisites voids the image and ends the order
- **Dependency Awareness**: Ensure all required dependencies are present before installation (e.g., `runtime_ready` for `print_ready`)

## Execution Checklist
1. **Inspect Initial State**: 
   - Use `inspect` to confirm `export_ready` is in `available_outputs`
   - Verify `preview_ready` and `print_ready` are not already present

2. **Install Preview Component**: 
   - Execute `install_preview` to produce `preview_ready`
   - Validate prerequisites using `component-installation-prerequisite-validation` before installation

3. **Install Print Component**: 
   - Execute `install_print` to produce `print_ready`
   - Validate prerequisites using `component-installation-prerequisite-validation` before installation

4. **Submit Installation**: 
   - Use `submit_installation` when `export_ready`, `preview_ready`, and `print_ready` are confirmed in `available_outputs`

## Cautions
- Installing duplicate components will void the image
- Always validate prerequisites before installation to avoid irreversible failures
- Do not install components outside the required outputs (export, preview, print)
- Ensure `runtime_ready` is available before installing `print_ready` (implicit from starting_stock)

Current observations and environment feedback always override this skill.