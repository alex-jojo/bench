# Install Export for Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export component to achieve `export_ready` as the sole required output, leveraging existing starting_stock components as prerequisites.

## Possible Strategies
1. **Direct Installation**: Since `export_ready` is the sole required output, install it directly using `install_export` after verifying it is not already available.
2. **Prerequisite Validation**: Confirm that `font_ready`, `glyph_ready`, `runtime_ready`, and `text_ready` (from starting_stock) are present to satisfy any implicit dependencies for `export_ready`.
3. **Minimal Calls**: Avoid unnecessary installations of unrelated components (e.g., `layout_ready`, `pdf_ready`) to conserve work units and calls.

## Retrieved Lessons
- **dependency-cu01-cu01-r01**: While a sequential installation order was observed, the starting_stock already includes prerequisites (`font_ready`, `glyph_ready`, `runtime_ready`, `text_ready`), making direct installation of `export_ready` valid.
- **dependency-cu01-cu01-r08**: Avoid redundant installations. Only install components explicitly required by the target output (`export_ready`).

## Execution Checklist
1. **Inspect Available Outputs**: Use `inspect` to confirm `export_ready` is not already in `available_outputs`.  
   - If `export_ready` is present, submission can proceed immediately.  
   - If not, proceed to install.  
2. **Install Export Component**: Execute `install_export` to produce `export_ready`.  
   - Ensure no prerequisites are missing (e.g., `font_ready`, `glyph_ready`, `runtime_ready`, `text_ready` are already present from starting_stock).  
3. **Submit Installation**: Use `submit_installation` once `export_ready` is confirmed in `available_outputs`.  

## Cautions
- **Prerequisite Assumption**: Assumes `font_ready`, `glyph_ready`, `runtime_ready`, and `text_ready` are sufficient prerequisites for `export_ready`. Verify with `inspect` if uncertainties exist.  
- **Single-Use Constraint**: Installing `export_ready` when it is already present or with missing prerequisites voids the image. Always check `available_outputs` before installation.  
- **Resource Management**: Use remaining work units efficiently. Installing unnecessary components risks exhausting resources before submission.  

Current observations and environment feedback always override this skill.