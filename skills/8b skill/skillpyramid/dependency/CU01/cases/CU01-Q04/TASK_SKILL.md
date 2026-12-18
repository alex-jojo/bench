# Install Print Workstation for Print Readiness

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Print component to achieve `print_ready` and submit the workstation, leveraging existing dependencies from starting_stock.

## Possible Strategies
1. **Direct Installation**: Install `print_ready` directly using `install_print` since required_output is explicitly `print_ready`.  
2. **Dependency Verification**: Confirm `glyph_ready`, `raster_ready`, and `runtime_ready` are already present in `starting_stock` to avoid redundant installations.  
3. **Single-Use Compliance**: Ensure no missing prerequisites for `print_ready` (validated by starting_stock) and avoid installing unrelated components.  

## Retrieved Lessons
- **Dependency Sequence (r13)**: `print_ready` requires `runtime_ready`, `glyph_ready`, and `raster_ready` to be present, which are already in starting_stock.  
- **Minimal Installations (r08)**: Avoid installing unnecessary components like `layout_ready` or `font_ready` to preserve work units.  
- **Submission Validity (r14)**: Submit only when `print_ready` is in `available_outputs` and no prerequisites are missing.  

## Execution Checklist
1. **Inspect Initial State**:  
   - Confirm `glyph_ready`, `raster_ready`, and `runtime_ready` are in `available_outputs` (starting_stock).  
   - Check `work_units` (≥1) and `remaining_calls` (≥2) for installation and submission.  

2. **Install Print Component**:  
   - Execute `install_print` to produce `print_ready`.  
   - Validate `print_ready` is added to `available_outputs` post-installation.  

3. **Submit Installation**:  
   - Use `submit_installation` only when `print_ready` is confirmed in `available_outputs`.  
   - Ensure no missing prerequisites or redundant components were installed.  

## Cautions
- **Prerequisite Risk**: If `print_ready` requires additional components (e.g., `text_ready`), this skill may fail. Verify dependencies explicitly.  
- **Work Unit Limit**: With 11 work units, ensure no unnecessary installations (e.g., `install_export`) to avoid exhausting resources.  
- **Order Sensitivity**: While `install_print` can be done immediately, reordering with `layout_ready` or `text_ready` may still succeed but is not required.  

Current observations and environment feedback always override this skill.