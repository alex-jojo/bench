# Print Installation Workstation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Print component (`print_ready`) when `glyph_ready` and `runtime_ready` are pre-installed, ensuring all prerequisites are met before submission.

## Possible Strategies
1. Verify `glyph_ready` and `runtime_ready` are available from starting_stock.
2. Install required prerequisites (font, text, raster) if missing.
3. Install `print_ready` via `install_print`.
4. Submit when `print_ready` is confirmed.

## Retrieved Lessons
- **Prerequisite Validation**: Always check available_outputs before installation (from `dependency-cu10-cu10-r18`).
- **Dependency Chain**: `print_ready` requires `runtime_ready`, `glyph_ready`, and potentially `font_ready`, `text_ready`, `raster_ready` (from `dependency-cu10-cu10-r13` and `dependency-cu10-cu10-r14`).
- **Single-Use Constraint**: Installing with missing prerequisites voids the image (from `dependency-cu10-cu10-r14`).

## Execution Checklist
1. **Inspect Initial State**:  
   - Use `inspect` to confirm `glyph_ready` and `runtime_ready` are in `available_outputs`.  
   - Check `remaining_work_units` (≥11) and `remaining_calls` (≥13).  

2. **Install Prerequisites (if missing)**:  
   - If `font_ready` is not available, install `font_ready` via `install_font`.  
   - If `text_ready` is not available, install `text_ready` via `install_text`.  
   - If `raster_ready` is not available, install `raster_ready` via `install_raster`.  

3. **Install Print Component**:  
   - Execute `install_print` to produce `print_ready`.  
   - Verify `print_ready` appears in `available_outputs` post-installation.  

4. **Submit Installation**:  
   - Use `submit_installation` only when `print_ready` is confirmed in `available_outputs`.  
   - Ensure no missing prerequisites (e.g., `font_ready`, `text_ready`, `raster_ready`) were overlooked.  

## Cautions
- **Missing Prerequisites**: Installing `print_ready` without `font_ready`, `text_ready`, or `raster_ready` will void the image (from `dependency-cu10-cu10-r14`).  
- **Resource Limits**: Use `inspect` to track work units; avoid exceeding 11 units.  
- **Order Dependency**: Prerequisites must be installed before `print_ready` (from `dependency-cu10-cu10-r13`).  
- **Submission Only When Ready**: Submit only after `print_ready` is confirmed; premature submission fails.  

Current observations and environment feedback always override this skill.