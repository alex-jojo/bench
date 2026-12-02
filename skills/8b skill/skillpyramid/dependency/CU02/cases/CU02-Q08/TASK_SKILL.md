# Install Export and Print Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export and Print components to meet the target output requirements and submit the completed workstation.

## Possible Strategies
1. Verify starting_stock contains necessary prerequisites (font_ready, glyph_ready, layout_ready, raster_ready, runtime_ready, text_ready).
2. Install Export component using `install_export` to produce `export_ready`.
3. Install Print component using `install_print` to produce `print_ready`.
4. Confirm both required outputs are ready in `available_outputs`.
5. Submit the work order using `submit_installation`.

## Retrieved Lessons
- **Sequential Dependency Chain**: Install components in sequence to avoid voiding the image (as seen in dependency-cu02-cu02-r07).
- **Prerequisite Independence**: Some components (like `font_ready`) do not require additional steps beyond starting_stock (as seen in dependency-cu02-cu02-r04).
- **Single-Use Installation**: Installing a component that is already ready or missing prerequisites permanently voids the image (as per common_instructions).

## Execution Checklist
1. **Inspect Initial State**: Use `inspect` to confirm starting_stock includes `font_ready`, `glyph_ready`, `layout_ready`, `raster_ready`, `runtime_ready`, and `text_ready`.  
2. **Install Export**: Execute `install_export` to generate `export_ready`.  
3. **Install Print**: Execute `install_print` to generate `print_ready`.  
4. **Verify Outputs**: Confirm `export_ready` and `print_ready` are in `available_outputs` via `inspect`.  
5. **Submit Work Order**: Call `submit_installation` only when both required outputs are confirmed.  

## Cautions
- **Prerequisite Check**: Ensure no missing dependencies for `export_ready` or `print_ready` (task does not specify, but assume none required).  
- **Work Unit Limits**: Each installation consumes 1 work unit; 11 units are available, so 2 installations are feasible.  
- **Avoid Duplicates**: Do not reinstall components already in `available_outputs`.  
- **Order Flexibility**: Independent installations may be reordered, but prioritize `install_export` and `install_print` as per task requirements.  

Current observations and environment feedback always override this skill.