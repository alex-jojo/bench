# Install Export, Preview, and Print Components

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export, Preview, and Print components to meet the target output requirements while ensuring all prerequisites are satisfied.

## Possible Strategies
1. Verify `runtime_ready` is available (already in starting_stock)
2. Install `export_ready`, `preview_ready`, and `print_ready` in parallel when prerequisites are satisfied
3. Submit the completed workstation once all required outputs are available

## Retrieved Lessons
- **Runtime Prerequisite**: Confirm `runtime_ready` is available before proceeding (already present in starting_stock)
- **Dependency Validation**: Verify dependencies before installation to avoid voiding the image
- **Single-Use Constraint**: Installing components with missing prerequisites will void the image

## Execution Checklist
1. **Inspect Initial State**: 
   - Confirm `runtime_ready` is in `available_outputs` (already present)
   - Check `available_outputs` contains `font_ready`, `glyph_ready`, and `runtime_ready` from starting_stock

2. **Install Export Component**:
   - Execute `install_export` to produce `export_ready`
   - Verify `export_ready` appears in `available_outputs` after installation

3. **Install Preview Component**:
   - Execute `install_preview` to produce `preview_ready`
   - Verify `preview_ready` appears in `available_outputs` after installation

4. **Install Print Component**:
   - Execute `install_print` to produce `print_ready`
   - Verify `print_ready` appears in `available_outputs` after installation

5. **Submit Installation**:
   - Execute `submit_installation` when all required outputs (`export_ready`, `preview_ready`, `print_ready`) are available
   - Confirm submission completes successfully

## Cautions
- Installing components with missing prerequisites will void the image
- Ensure no duplicate installations (check `available_outputs` before installing)
- Work units are limited (11 available; this workflow uses 3 units for installations)
- Verify all required outputs are present before submission
Current observations and environment feedback always override this skill.