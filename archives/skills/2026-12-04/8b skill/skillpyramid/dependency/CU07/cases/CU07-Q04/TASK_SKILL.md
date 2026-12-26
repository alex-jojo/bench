# Print Ready Installation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Print component to achieve `print_ready` output when prerequisites are met, using minimal calls and work units.

## Possible Strategies
1. Verify that all prerequisites (`font_ready`, `glyph_ready`, `layout_ready`, `raster_ready`, `runtime_ready`, `text_ready`) are already available from starting_stock.
2. Install the `print` component using `install_print` to produce `print_ready`.
3. Submit the installation once `print_ready` is confirmed.

## Retrieved Lessons
- **Prerequisite Validation**: The starting_stock already includes `font_ready`, `glyph_ready`, `layout_ready`, `raster_ready`, `runtime_ready`, and `text_ready`, fulfilling all dependencies for `print_ready` (as inferred from dependency-cu07-cu07-r13 and runtime-glyph-installation).
- **Single-Use Installation**: Installing `print` directly is valid since no prerequisites are missing. Reusing existing components avoids unnecessary steps.
- **Resource Efficiency**: With 11 work units available, installing `print` consumes 1 unit, leaving 10 for potential future steps (though submission is the final action).

## Execution Checklist
1. **Inspect Initial State**:  
   - Confirm `print_ready` is not in `available_outputs`.  
   - Verify all prerequisites (`font_ready`, `glyph_ready`, `layout_ready`, `raster_ready`, `runtime_ready`, `text_ready`) are present.  

2. **Install Print Component**:  
   - Execute `install_print` to produce `print_ready`.  
   - Ensure no irreversible failures (e.g., installing a component already ready).  

3. **Submit Installation**:  
   - Use `submit_installation` once `print_ready` is confirmed in `available_outputs`.  
   - Validate that no missing components exist (e.g., `layout_ready` or `text_ready` are already present).  

## Cautions
- **Prerequisite Dependency**: If `print_ready` implicitly depends on an unlisted component (e.g., `pdf_ready`), this sequence may fail. However, the starting_stock does not include such components, so risks are minimized.  
- **Work Unit Allocation**: Reserve sufficient work units (11 available) to avoid premature exhaustion. Installing `print` consumes 1 unit, leaving 10 for potential future steps.  
- **Irreversible Failures**: Installing `print` without prerequisites (e.g., missing `raster_ready`) voids the image. However, the starting_stock includes all required components.  
- **Submission Timing**: Submit only when `print_ready` is explicitly available in `available_outputs` to avoid invalid submissions.  

Current observations and environment feedback always override this skill.