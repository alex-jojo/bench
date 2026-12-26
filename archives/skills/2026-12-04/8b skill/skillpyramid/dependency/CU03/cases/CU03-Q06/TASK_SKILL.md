# Export, Preview, and Print Workstation Installation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install `export_ready`, `preview_ready`, and `print_ready` components on the workstation, leveraging existing `font_ready`, `glyph_ready`, and `runtime_ready` foundations.

## Possible Strategies
1. Confirm foundational components (`runtime_ready`, `glyph_ready`) are available
2. Install required dependencies for preview and print
3. Install target components in parallel
4. Submit installation when all outputs are ready

## Retrieved Lessons
- **Runtime/Glyph Foundation**: Use `install-runtime-and-glyph` to establish foundational components (already satisfied in this case)
- **Print Dependency Chain**: Requires `font_ready` (available) and `raster_ready` (must be installed)
- **Preview Prerequisites**: Requires `layout_ready` or `text_ready` (must be installed)
- **Work Unit Management**: 11 available units for 6 installation steps

## Execution Checklist
1. **Confirm Foundations**:  
   - `inspect` to verify `runtime_ready` and `glyph_ready` are in `available_outputs`  
   - (Already satisfied from starting_stock)

2. **Install Dependencies**:  
   - `install_raster` (1 work unit) → produces `raster_ready`  
   - `install_layout` (1 work unit) → produces `layout_ready`  
   - `install_text` (1 work unit) → produces `text_ready`  

3. **Install Target Components**:  
   - `install_export` (1 work unit) → produces `export_ready`  
   - `install_preview` (1 work unit) → produces `preview_ready`  
   - `install_print` (1 work unit) → produces `print_ready`  

4. **Submit Installation**:  
   - `submit_installation` (0 work units) → ends the work order  

## Cautions
- **Prerequisite Validation**: Installing `preview` or `print` without required dependencies will void the image  
- **Work Unit Limits**: 11 units available for 6 installation steps (5 units remaining after submission)  
- **Component Order**: Dependencies must be installed before target components  
- **Submission Requirement**: All three target outputs (`export_ready`, `preview_ready`, `print_ready`) must be confirmed in `available_outputs` before submission  

Current observations and environment feedback always override this skill.