# Export, Preview, and Print Installation  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Install `export_ready`, `preview_ready`, and `print_ready` on a workstation with preloaded `font_ready`, `glyph_ready`, and `runtime_ready`, using the fewest calls.  

## Possible Strategies  
1. Verify missing prerequisites (`text_ready`, `layout_ready`, `raster_ready`) using `inspect`.  
2. Install foundational components (`text`, `layout`) to satisfy dependencies for Export and Preview.  
3. Install Export, Preview, and Print in sequence, ensuring prerequisites are met.  
4. Submit when all required outputs are ready.  

## Retrieved Lessons  
- **dependency-cu02-cu02-r14**: Preview requires `layout_ready`, which must be installed explicitly.  
- **dependency-cu02-cu02-r11**: Preview and Screen require the foundational `runtime → glyph → font → text → layout` sequence.  
- **dependency-cu02-cu02-r13**: Print requires `raster_ready` in addition to the foundational sequence.  

## Execution Checklist  
1. **Inspect** the current state to confirm `text_ready` and `layout_ready` are missing.  
2. **Install `text`** → produces `text_ready` (prerequisite for Export and Preview).  
3. **Install `layout`** → produces `layout_ready` (prerequisite for Preview).  
4. **Install `export`** → produces `export_ready` (requires `text_ready`, `layout_ready`).  
5. **Install `preview`** → produces `preview_ready` (requires `layout_ready`).  
6. **Install `raster`** → produces `raster_ready` (prerequisite for Print).  
7. **Install `print`** → produces `print_ready` (requires `raster_ready`).  
8. **Submit** when `export_ready`, `preview_ready`, and `print_ready` are all in `available_outputs`.  

## Cautions  
- Installing components with unmet prerequisites (e.g., `preview` without `layout`) will void the image.  
- Reinstalling already-ready components (e.g., `font_ready`) will void the image.  
- Ensure `work_units` are sufficient before committing to installations.  

Current observations and environment feedback always override this skill.