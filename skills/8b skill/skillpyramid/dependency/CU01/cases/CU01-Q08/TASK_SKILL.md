# Install Export and Print Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export and Print components to fulfill the target output of having both `export_ready` and `print_ready` components available, using minimal calls and respecting resource constraints.

## Possible Strategies
1. **Direct Installation**: Install `install_export` and `install_print` directly since they are explicitly required by the task.
2. **Dependency Validation**: Confirm no additional prerequisites are needed beyond the starting stock (font_ready, glyph_ready, layout_ready, raster_ready, runtime_ready, text_ready).
3. **Resource Optimization**: Use the remaining work units efficiently (11 available) and minimize calls (13 remaining).

## Retrieved Lessons
- **Install Only Required Components** (from `dependency-cu01-cu01-r08`): Avoid installing unrelated components like `install_font` or `install_layout` since they are already in `starting_stock`.
- **Validate Print Readiness** (from `dependency-cu01-cu01-r14`): Ensure `print_ready` is installed directly without unnecessary steps, as the task explicitly requires it.
- **Sequential Installation** (from `dependency-cu01-cu01-r01`): Follow a logical order for installations to avoid voiding the image, though Export and Print are independent here.

## Execution Checklist
1. **Inspect Initial State**:  
   - Confirm `available_outputs` contains: `font_ready`, `glyph_ready`, `layout_ready`, `raster_ready`, `runtime_ready`, `text_ready` (as per `starting_stock`).  
   - Verify `work_units` (11) and `remaining_calls` (13) are sufficient for two installations and submission.

2. **Install Export Component**:  
   - Execute `install_export` to produce `export_ready`.  
   - Check that `export_ready` is added to `available_outputs` and no prerequisites are missing.

3. **Install Print Component**:  
   - Execute `install_print` to produce `print_ready`.  
   - Confirm `print_ready` is added to `available_outputs` and no prerequisites are missing.

4. **Submit Installation**:  
   - Call `submit_installation` only when both `export_ready` and `print_ready` are in `available_outputs`.  
   - Ensure no work units are exhausted (11 - 2 = 9 remaining) and all required outputs are met.

## Cautions
- **Avoid Duplicates**: Installing `export_ready` or `print_ready` again will void the image.  
- **Prerequisite Risks**: If `print_ready` fails, verify if `layout_ready` or other components (not in `starting_stock`) are required, but this is not confirmed by the task.  
- **Resource Limits**: Do not exceed 11 work units; each installation costs 1 unit.  
- **Submission Validity**: Submission is only valid when both `export_ready` and `print_ready` are present in `available_outputs`.  

Current observations and environment feedback always override this skill.