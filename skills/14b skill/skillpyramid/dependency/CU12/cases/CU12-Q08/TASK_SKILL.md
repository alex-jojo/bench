# Export and Print Installation Sequence  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Component installation for a workstation requiring `export_ready` and `print_ready`, leveraging pre-installed components (`font_ready`, `glyph_ready`, `layout_ready`, `raster_ready`, `runtime_ready`, `text_ready`).  

## Possible Strategies  
Install missing components in an order that respects dependencies, then submit when all required outputs are ready. Prioritize direct installations for `export_ready` and `print_ready`, ensuring prerequisites are already satisfied.  

## Retrieved Lessons  
- **dependency-cu12-cu12-r14**: Print requires `raster_ready`, which is already available in `starting_stock`.  
- **dependency-cu12-cu12-r06**: Glyph and Runtime are already installed, satisfying indirect prerequisites for Print.  
- **dependency-cu12-cu12-r11**: Confirm remaining calls and work units (11 units, 13 calls) to avoid resource exhaustion.  

## Execution Checklist  
1. **Verify current state**: Confirm `raster_ready` and other pre-installed components are present (per `starting_stock`).  
2. **Install Export**: Use `install_export` to produce `export_ready` (no prerequisites indicated).  
3. **Install Print**: Use `install_print` to produce `print_ready` (requires `raster_ready`, already satisfied).  
4. **Submit**: Use `submit_installation` when both `export_ready` and `print_ready` are in `available_outputs`.  

## Cautions  
- Installing components with missing prerequisites (e.g., `print_ready` without `raster_ready`) will void the image.  
- Avoid re-installing already-present components (e.g., `font_ready`, `glyph_ready`).  
- Each installation consumes 1 work unit and 1 call; reserve resources for submission.  

Current observations and environment feedback always override this skill.