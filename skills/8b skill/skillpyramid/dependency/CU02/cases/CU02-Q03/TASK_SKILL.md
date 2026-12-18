# Print Ready Installation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Print component to achieve `print_ready` output with minimal calls while validating dependencies.

## Possible Strategies
1. **Inspect Initial State**: Verify available outputs and resource counts to identify missing prerequisites for `print_ready`.
2. **Direct Installation**: Install `print_ready` directly if dependencies are already met in `starting_stock`.
3. **Dependency Validation**: If prerequisites are missing, install them first to avoid irreversible failures.
4. **Submission**: Submit the work image once `print_ready` is confirmed in `available_outputs`.

## Retrieved Lessons
- **dependency-cu02-cu02-r16**: Prioritize required output (`print_ready`) but validate dependencies before installation. Avoid installing unrelated components.
- **linear-dependency-resolution-framework**: Sequentially install prerequisites if dependencies are unmet, but this task prioritizes direct installation due to limited calls.
- **dependency-cu02-cu02-r05**: `runtime_ready` is already present, which may satisfy prerequisites for `print_ready`.

## Execution Checklist
1. **Inspect Available Outputs**:  
   - Use `inspect` to confirm `glyph_ready` and `runtime_ready` are available (as per `starting_stock`).  
   - Check if `print_ready` is already in `available_outputs` (unlikely, as it is the target output).  

2. **Install Print Component**:  
   - Execute `install_print` to produce `print_ready`.  
   - **Note**: If this fails due to missing prerequisites (e.g., `layout_ready`, `raster_ready`), re-evaluate dependencies.  

3. **Submit Installation**:  
   - Call `submit_installation` only when `print_ready` is confirmed in `available_outputs` and no prerequisites are missing.  

## Cautions
- **Dependency Risks**: If `install_print` fails with `missing_processing_prerequisite`, verify if `layout_ready` or other components are required.  
- **Resource Limits**: Ensure sufficient work units (11 available) for installation attempts.  
- **Irreversible Failures**: Avoid installing unrelated components (e.g., `font_ready`, `text_ready`) to prevent voiding the image.  

Current observations and environment feedback always override this skill.