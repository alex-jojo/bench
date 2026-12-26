# Install Export, Preview, and Print Components

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export, Preview, and Print components to meet the workstation delivery target, then submit the completed installation.

## Possible Strategies
1. **Verify Starting Stock**: Confirm that `font_ready`, `glyph_ready`, and `runtime_ready` are already available from the starting stock.
2. **Install Required Components**: Use `install_export`, `install_preview`, and `install_print` to generate the required outputs (`export_ready`, `preview_ready`, `print_ready`). These components are independent and can be installed in any order.
3. **Submission**: Once all three required outputs are confirmed in `available_outputs`, use `submit_installation` to finalize the work order.

## Retrieved Lessons
- **Prerequisite Validation** (from `dependency-cu04-cu04-r08`): Ensure no missing prerequisites for installation. While no explicit dependencies are defined for `export`, `preview`, or `print`, avoid installing components that could conflict with existing outputs.
- **Resource Management** (from `dependency-cu04-cu04-r15`): Use the limited work units efficiently (11 available). Each installation consumes 1 unit, leaving 8 for potential retries or additional steps.
- **Single-Use Constraint** (from `dependency-cu04-cu04-r01`): Avoid reinstalling components already in `available_outputs` (e.g., `font_ready`, `glyph_ready`, `runtime_ready`) to prevent voiding the image.

## Execution Checklist
1. **Inspect Initial State**: Use `inspect` to confirm `font_ready`, `glyph_ready`, and `runtime_ready` are in `available_outputs`.  
2. **Install Export**: Execute `install_export` to produce `export_ready`.  
3. **Install Preview**: Execute `install_preview` to produce `preview_ready`.  
4. **Install Print**: Execute `install_print` to produce `print_ready`.  
5. **Submit Installation**: Once all three required outputs (`export_ready`, `preview_ready`, `print_ready`) are in `available_outputs`, use `submit_installation` to finalize the order.  

## Cautions
- **Missing Prerequisites**: If any installation fails due to unmet dependencies (e.g., `raster_ready` or `screen_ready`), the image will be voided. Reinstall only if dependencies are explicitly resolved.  
- **Work Unit Limits**: With 11 work units available, prioritize installing required components first to avoid resource exhaustion.  
- **Submission Timing**: Submit only when all required outputs are explicitly listed in `available_outputs` to avoid invalid submissions.  
- **No Redundant Installs**: Do not reinstall `font_ready`, `glyph_ready`, or `runtime_ready` as they are already present in the starting stock.  

Current observations and environment feedback always override this skill.