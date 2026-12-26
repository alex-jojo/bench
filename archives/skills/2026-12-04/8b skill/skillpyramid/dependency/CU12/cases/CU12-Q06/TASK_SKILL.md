# Install Export, Preview, and Print Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export, Preview, and Print components to meet the target workstation configuration with export_ready, preview_ready, and print_ready outputs.

## Possible Strategies
1. Install prerequisite components for Preview (layout_ready, raster_ready) before installing Preview
2. Install Export and Print components directly as they have no explicit dependencies
3. Validate each installation step to avoid irreversible failures
4. Submit only when all required outputs are explicitly available

## Retrieved Lessons
- **Prerequisite Validation**: Always check available_outputs before installing components (from component-installation-dependency-verification)
- **Dependency Chain**: Preview requires layout_ready and raster_ready (from dependency-cu12-cu12-r12)
- **Single-Use Constraint**: Installing components with missing prerequisites voids the image (from dependency-cu12-cu12-r13)
- **Work Unit Management**: Limited work_units (11 available) require efficient installation sequencing (from install-component-with-dependency-verification)

## Execution Checklist
1. **Inspect Initial State**: 
   - Confirm starting_stock contains font_ready, glyph_ready, runtime_ready
   - Verify available_outputs is empty
   - Check work_units = 11

2. **Install Layout**:
   - Execute: install_layout
   - Validate: layout_ready in available_outputs
   - Work units remaining: 10

3. **Install Raster**:
   - Execute: install_raster
   - Validate: raster_ready in available_outputs
   - Work units remaining: 9

4. **Install Preview**:
   - Execute: install_preview
   - Validate: preview_ready in available_outputs
   - Work units remaining: 8

5. **Install Export**:
   - Execute: install_export
   - Validate: export_ready in available_outputs
   - Work units remaining: 7

6. **Install Print**:
   - Execute: install_print
   - Validate: print_ready in available_outputs
   - Work units remaining: 6

7. **Submit Installation**:
   - Execute: submit_installation
   - Confirm: export_ready, preview_ready, print_ready all in available_outputs
   - Final work units remaining: 6

## Cautions
- Installing layout/raster after preview may cause irreversible failure if dependencies are not met
- Work units are limited - optimize installation order to avoid exceeding 11 units
- Always inspect available_outputs before installing new components
- Submit only when all required outputs (export_ready, preview_ready, print_ready) are explicitly listed
Current observations and environment feedback always override this skill.