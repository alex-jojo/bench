# Install Export and Preview Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the `export_ready` and `preview_ready` components on the work image and submit the completed workstation when both outputs are available.

## Possible Strategies
1. Verify starting_stock contains `font_ready`, `glyph_ready`, `runtime_ready`, and `text_ready` (already confirmed).
2. Install `export_ready` using `install_export` (no prerequisites missing).
3. Install `preview_ready` using `install_preview` (ensure no unresolved dependencies from retrieved skills).
4. Submit the workstation once both required outputs are confirmed.

## Retrieved Lessons
- **runtime-glyph-installation**: Critical for foundational prerequisites, but not directly needed here since `runtime_ready` is already in starting_stock.
- **dependency-cu07-cu07-r01**: Highlights sequential installation for export readiness, but this task only requires `export_ready` and `preview_ready`.
- **dependency-cu07-cu07-r06**: Warns about potential preview prerequisites; assume no missing dependencies for this task.

## Execution Checklist
1. **Confirm starting_stock**: Ensure `font_ready`, `glyph_ready`, `runtime_ready`, and `text_ready` are present (already satisfied).  
2. **Install export_ready**:  
   - Use `install_export` to produce `export_ready`.  
   - Check `available_outputs` to confirm `export_ready` is added.  
3. **Install preview_ready**:  
   - Use `install_preview` to produce `preview_ready`.  
   - Verify `preview_ready` is available in `available_outputs` (no unresolved dependencies assumed).  
4. **Submit installation**:  
   - Use `submit_installation` only when both `export_ready` and `preview_ready` are confirmed in `available_outputs`.  

## Cautions
- **Prerequisite validation**: Ensure no hidden dependencies for `preview_ready` (e.g., work units or unlisted components).  
- **Work unit limits**: 11 work units are available for 2 installations (sufficient).  
- **Irreversible failure**: Installing a component with missing prerequisites (e.g., `preview_ready` without required inputs) voids the image.  
- **Submission timing**: Submit only after both outputs are explicitly confirmed in `available_outputs`.  

Current observations and environment feedback always override this skill.