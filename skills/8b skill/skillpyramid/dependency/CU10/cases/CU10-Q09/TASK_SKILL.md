# Install Preview and Print for Export Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Preview and Print components to meet the workstation's target output requirements while optimizing resource usage.

## Possible Strategies
1. Verify `export_ready` is already present from starting_stock.
2. Install `preview_ready` using `install_preview` after confirming prerequisites.
3. Install `print_ready` using `install_print` after confirming prerequisites.
4. Submit installation when all required outputs (`export_ready`, `preview_ready`, `print_ready`) are available.

## Retrieved Lessons
- **Print Installation (dependency-cu10-cu10-r13):** Requires `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, and `raster_ready` (all present in starting_stock). Install `print_ready` after these are confirmed.
- **Preview Readiness (dependency-cu10-cu10-r11):** Direct installation is valid if prerequisites (e.g., `runtime_ready`, `font_ready`, `glyph_ready`) are met. Starting_stock includes these.
- **Export Dependency (dependency-cu10-cu10-r01):** `export_ready` is pre-installed and does not require additional steps.

## Execution Checklist
1. **Inspect Initial State**  
   - Use `inspect` to confirm `export_ready` is present and no other required outputs are missing.  
   - Verify `available_outputs` includes `export_ready`, `font_ready`, `glyph_ready`, `raster_ready`, `runtime_ready`, `text_ready` (all from starting_stock).  

2. **Install Preview**  
   - Execute `install_preview` to produce `preview_ready`.  
   - Check `available_outputs` post-installation to confirm `preview_ready` is added.  

3. **Install Print**  
   - Execute `install_print` to produce `print_ready`.  
   - Ensure `available_outputs` includes `print_ready` after installation.  

4. **Submit Installation**  
   - Use `submit_installation` only when `export_ready`, `preview_ready`, and `print_ready` are all present in `available_outputs`.  

## Cautions
- **Avoid Redundant Installs:** Do not install `export_ready` as it is already in starting_stock.  
- **Work Unit Management:** Ensure sufficient work_units (starting at 11; 2 units used for installations, leaving 9).  
- **Prerequisite Checks:** Use `inspect` before each installation to confirm missing components (e.g., `preview_ready` depends on `runtime_ready`, `font_ready`, `glyph_ready`).  
- **Error Handling:** If `install_print` fails, verify all prerequisites (e.g., `raster_ready`) are present and work_units are sufficient.  

Current observations and environment feedback always override this skill.