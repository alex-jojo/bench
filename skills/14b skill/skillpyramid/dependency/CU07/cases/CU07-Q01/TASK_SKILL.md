# Export and Preview Installation Sequence  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Install Export and Preview components on a workstation with minimal calls, leveraging existing font, glyph, runtime, and text components.  

## Possible Strategies  
1. **Prerequisite Validation**: Confirm dependencies for Export (`layout_ready`) and Preview (`layout_ready`, `screen_ready`) via inspection.  
2. **Sequential Installation**: Install missing prerequisites (layout, screen) first, followed by Export and Preview.  
3. **Resource Optimization**: Reuse existing components to avoid redundant installations and conserve work units.  

## Retrieved Lessons  
- **component-installation-sequencing-with-prerequisite-validation**: Ensures dependencies like `layout_ready` (for Export) and `screen_ready` (for Preview) are explicitly satisfied before installation.  
- **dependency-cu07-cu07-r01**: Confirms Export requires `layout_ready` and prior components like glyph, font, text.  
- **dependency-cu07-cu07-r11**: Highlights Preview’s dependency on `layout_ready` and `screen_ready`, requiring sequential installation.  

## Execution Checklist  
1. **Inspect** the current image to confirm `available_outputs` includes `font_ready`, `glyph_ready`, `runtime_ready`, `text_ready` (as per starting_stock) and identifies missing `layout_ready`, `screen_ready`, `export_ready`, `preview_ready`.  
2. **Install `layout_ready`** if not already present (prerequisite for Export).  
3. **Install `screen_ready`** if not already present (prerequisite for Preview).  
4. **Install `export_ready`** using `install_export` (requires `layout_ready`).  
5. **Install `preview_ready`** using `install_preview` (requires `layout_ready` and `screen_ready`).  
6. **Submit** via `submit_installation` only when both `export_ready` and `preview_ready` are confirmed in `available_outputs`.  

## Cautions  
- **Dependency Violations**: Installing Export without `layout_ready` or Preview without `layout_ready`/`screen_ready` will void the image.  
- **Redundant Installs**: Avoid re-installing components already in `starting_stock` (e.g., `font_ready`, `glyph_ready`).  
- **Resource Constraints**: Use 11 work units efficiently (4 installations + 1 submit = 5 calls; remaining calls: 8).  
- **Order Sensitivity**: Preview installation must follow layout and screen installation to avoid voiding the image.  

Current observations and environment feedback always override this skill.