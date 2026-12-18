# Print Ready Installation Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Print component to achieve `print_ready` status while validating dependencies and managing resources efficiently.

## Possible Strategies
1. **Prioritize Required Output**: Focus on installing `print_ready` directly after validating its dependencies.
2. **Dependency Validation**: Confirm that all prerequisites for `print_ready` (e.g., `raster_ready`) are already present in `starting_stock`.
3. **Minimal Installation**: Avoid installing non-essential components to conserve work units and prevent image voidance.

## Retrieved Lessons
- **dependency-cu02-cu02-r16**: Prioritize `print_ready` over unrelated components to avoid resource waste and image voidance.
- **linear-dependency-resolution-framework**: Install prerequisites in sequence if needed, but leverage existing `starting_stock` (e.g., `raster_ready`) to skip redundant steps.
- **dependency-cu02-cu02-r14**: Validate `print_ready` prerequisites before installation to prevent irreversible failures.

## Execution Checklist
1. **Inspect Initial State**:  
   - Use `inspect` to confirm `available_outputs` includes `raster_ready` (from `starting_stock`).  
   - Verify `work_units` (11 remaining) and `remaining_calls` (13).  

2. **Install Print Component**:  
   - Execute `install_print` to produce `print_ready`.  
   - **Condition**: Only proceed if `raster_ready` is already present (no additional prerequisites needed).  

3. **Submit Installation**:  
   - Call `submit_installation` once `print_ready` is confirmed in `available_outputs`.  
   - **Validation**: Ensure no missing prerequisites and sufficient work units remain.  

## Cautions
- **Avoid Redundant Steps**: Installing non-essential components (e.g., `glyph_ready`, `font_ready`) consumes work units and risks voiding the image.  
- **Dependency Risks**: If `print_ready` requires unlisted prerequisites (e.g., `layout_ready`), the task may fail. Reinspect if `submit_installation` fails.  
- **Work Unit Limits**: With 11 units available, prioritize critical steps to ensure submission within call limits.  

Current observations and environment feedback always override this skill.