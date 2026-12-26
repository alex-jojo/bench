# Export, Preview, and Print Installation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export, Preview, and Print components to achieve the required outputs (export_ready, preview_ready, print_ready) while managing work units and release candidates efficiently.

## Possible Strategies
1. **Inspect** the current state to confirm required outputs are not already available.  
2. **Install missing components** (Export, Preview, Print) in any order, ensuring no prerequisites are missing.  
3. **Submit** once all required outputs are ready.  

## Retrieved Lessons
- **Sequential Component Installation**: Install components in a valid sequence to avoid voiding the image (e.g., ensure no component is installed without prerequisites).  
- **Resource Management**: Monitor work units and release candidates to avoid exceeding limits.  

## Execution Checklist
1. **Inspect** the current image to verify that `export_ready`, `preview_ready`, and `print_ready` are not already available.  
2. **Install** the `install_export` tool to produce `export_ready`.  
3. **Install** the `install_preview` tool to produce `preview_ready`.  
4. **Install** the `install_print` tool to produce `print_ready`.  
5. **Submit** the work order using `submit_installation` once all three outputs are confirmed in `available_outputs`.  

## Cautions
- **Do not install components already ready** (e.g., `export_ready` is already present, avoid reinstalling).  
- **Monitor work units** to ensure installations do not exceed the available limit (11 work units).  
- **Submit only when all required outputs are ready** to avoid invalid submissions.  
- **Avoid installing non-required components** (e.g., `font_ready`, `glyph_ready`) as they are already available and not part of the target.  

Current observations and environment feedback always override this skill.