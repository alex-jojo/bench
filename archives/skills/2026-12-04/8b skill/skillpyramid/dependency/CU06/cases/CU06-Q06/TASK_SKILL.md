# Export, Preview, and Print Installation Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export, Preview, and Print components to meet the target workstation configuration, leveraging prerequisite validation and optimal installation sequencing.

## Possible Strategies
1. Validate dependencies using shared prerequisite validation logic
2. Install required components in dependency-validated order
3. Prioritize components with explicit dependency requirements first

## Retrieved Lessons
- Use prerequisite-validation-installation for dependency checks
- Install layout_ready before print_ready (from dependency-cu06-cu06-r14)
- Install screen_ready before preview_ready (from dependency-cu06-cu06-r11)
- Maintain work unit efficiency with 11 available units

## Execution Checklist
1. **Initial Inspection**: 
   - Confirm available_outputs contains font_ready, glyph_ready, runtime_ready
   - Verify work_units (11) and remaining_calls (13)

2. **Dependency Validation**:
   - Use `inspect` to confirm no missing prerequisites for export_ready
   - Validate layout_ready prerequisite for print_ready
   - Validate screen_ready prerequisite for preview_ready

3. **Component Installation**:
   - Install layout_ready (if missing) using install_layout
   - Install screen_ready (if missing) using install_screen
   - Install export_ready using install_export
   - Install preview_ready using install_preview
   - Install print_ready using install_print

4. **Final Verification**:
   - Confirm all required outputs (export_ready, preview_ready, print_ready) are in available_outputs
   - Ensure no prerequisites were missing during validation

## Cautions
- Installing components with missing prerequisites will void the image
- Work units are limited (11 available) - optimize installation order
- Reordering installations may require re-validation of dependencies
- Submission only when all three target outputs are confirmed ready

Current observations and environment feedback always override this skill.