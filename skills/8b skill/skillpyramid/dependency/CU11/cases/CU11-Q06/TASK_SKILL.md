# Install Export, Preview, and Print Components

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export, Preview, and Print components to meet the target workstation requirements, leveraging existing foundational components (font_ready, glyph_ready, runtime_ready) to minimize redundant installations.

## Possible Strategies
Install the required components in parallel when prerequisites are satisfied, then submit. Leverage existing foundational components to avoid unnecessary steps.

## Retrieved Lessons
- **install-runtime-glyph-font-sequence**: Validate that foundational components (font_ready, glyph_ready, runtime_ready) are already present in starting_stock.
- **dependency-cu11-cu11-r11**: Use sequential installation for preview readiness, but only install required components (layout_ready, pdf_ready, screen_ready) if explicitly needed.
- **dependency-cu11-cu11-r12**: Ensure preview_ready dependencies are met before installation, but prioritize required outputs (export_ready, preview_ready, print_ready) directly.

## Execution Checklist
1. **Confirm Foundational Components**:  
   - Check `available_outputs` contains `font_ready`, `glyph_ready`, `runtime_ready` (already in starting_stock).  
   - Skip reinstalling these components.

2. **Install Export Component**:  
   - Execute `install_export` to produce `export_ready`.  
   - Verify `export_ready` is added to `available_outputs`.

3. **Install Preview Component**:  
   - Execute `install_preview` to produce `preview_ready`.  
   - Verify `preview_ready` is added to `available_outputs`.  
   - **Note**: Ensure no missing prerequisites (e.g., `layout_ready`, `text_ready`) if required by hidden dependencies.

4. **Install Print Component**:  
   - Execute `install_print` to produce `print_ready`.  
   - Verify `print_ready` is added to `available_outputs`.

5. **Submit Installation**:  
   - Execute `submit_installation` only when all required outputs (`export_ready`, `preview_ready`, `print_ready`) are in `available_outputs`.  
   - Confirm `remaining_calls` allows submission (minimum 1 call required).

## Cautions
- **Avoid Reinstalling**: Do not reinstall `font_ready`, `glyph_ready`, or `runtime_ready` as they are already present.  
- **Prerequisite Checks**: If `preview_ready` fails, inspect `available_outputs` for missing dependencies (e.g., `layout_ready`, `text_ready`).  
- **Work Unit Management**: Monitor `work_units` (initial 11 units; 3 calls for installations + 1 for submission = 4 units used).  
- **Order Sensitivity**: Installing components out of sequence (e.g., `preview_ready` before `layout_ready`) voids the image.  
- **Submission Timing**: Submit only when all required outputs are confirmed in `available_outputs` to avoid invalid submissions.  

Current observations and environment feedback always override this skill.