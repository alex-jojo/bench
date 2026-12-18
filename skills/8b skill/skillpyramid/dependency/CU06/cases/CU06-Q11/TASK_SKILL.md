# Preview and Print Installation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Preview and Print components to meet the target output requirements while respecting dependency rules and resource constraints.

## Possible Strategies
1. Verify current available outputs and remaining resources
2. Install required components in sequential order while respecting dependencies
3. Submit the installation when both required outputs are ready

## Retrieved Lessons
- Use sequential-component-installation pattern for dependency management
- Validate prerequisites before installing target components (dependency-cu06-cu06-r18)
- Follow the print-ready installation sequence (dependency-cu06-cu06-r13)

## Execution Checklist
1. **Inspect Current State**  
   Use `inspect` to confirm available_outputs contains:  
   - font_ready, glyph_ready, layout_ready, raster_ready, runtime_ready, screen_ready, text_ready  
   - Missing components: pdf_ready, export_ready, preview_ready, print_ready  

2. **Install PDF Component**  
   Execute `install_pdf` to create `pdf_ready` (required for export)  
   *Work units used: 1*  

3. **Install Export Component**  
   Execute `install_export` to create `export_ready` (required for preview)  
   *Work units used: 2*  

4. **Install Preview Component**  
   Execute `install_preview` to create `preview_ready`  
   *Work units used: 3*  

5. **Install Print Component**  
   Execute `install_print` to create `print_ready` (requires preview and other prerequisites)  
   *Work units used: 4*  

6. **Verify Completion**  
   Confirm `available_outputs` contains both `preview_ready` and `print_ready`  

7. **Submit Installation**  
   Execute `submit_installation` to finalize the work order  
   *Work units used: 0*  

## Cautions
- Installing already-ready components will void the image
- Missing prerequisites will cause installation failure
- Work units are limited (11 available)
- Ensure all dependencies are met before installing Print
- Do not install unnecessary components that could consume work units