# Workstation Export, Preview, and Print Installation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export, Preview, and Print components when starting stock includes Font, Glyph, and Runtime, ensuring all required outputs are available before submission.

## Possible Strategies
1. Validate prerequisites for each component using `inspect`  
2. Install Export, Preview, and Print components in parallel  
3. Submit installation once all required outputs are confirmed

## Retrieved Lessons
- Use `inspect` to verify prerequisites before installing each component  
- Install components directly when their prerequisites are met  
- Submit only when all required outputs (export_ready, preview_ready, print_ready) are confirmed

## Execution Checklist
- **Inspect Prerequisites**: Use `inspect` to confirm `font_ready`, `glyph_ready`, and `runtime_ready` are in `available_outputs`  
- **Install Export**: Execute `install_export` to produce `export_ready`  
- **Install Preview**: Execute `install_preview` to produce `preview_ready`  
- **Install Print**: Execute `install_print` to produce `print_ready`  
- **Submit Installation**: Use `submit_installation` when all three required outputs are confirmed in `available_outputs`

## Cautions
- Installing components without prerequisite validation will void the image  
- Ensure all three required outputs are present before submission  
- Do not install unnecessary components that could cause irreversible failures