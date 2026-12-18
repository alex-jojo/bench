# Install Export and Print Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export and Print components to satisfy the target output of `export_ready AND print_ready` using the provided starting stock and available resources.

## Possible Strategies
1. **Prioritize Required Outputs**: Directly install `export_ready` and `print_ready` since their prerequisites are already met in the starting stock.
2. **Sequential Validation**: Use `inspect` to confirm all dependencies are satisfied before installation.
3. **Efficient Resource Use**: Complete the task within 11 work units and 13 remaining calls by avoiding unnecessary steps.

## Retrieved Lessons
- **dependency-cu02-cu02-r16**: Prioritize required outputs (`export_ready`, `print_ready`) over non-essential components to avoid voiding the image.
- **linear-dependency-resolution-framework**: Validate dependencies via `inspect` before installation to prevent irreversible failures.
- **dependency-cu02-cu02-r15**: Confirm `raster_ready` (a potential prerequisite for `print_ready`) is already in starting stock to avoid additional steps.

## Execution Checklist
1. **Inspect Initial State**:  
   - Use `inspect` to verify `font_ready`, `glyph_ready`, `layout_ready`, `raster_ready`, `runtime_ready`, and `text_ready` are present.  
   - Confirm `export_ready` and `print_ready` are not already in `available_outputs`.  

2. **Install Export Component**:  
   - Execute `install_export` to produce `export_ready`.  
   - Check `available_outputs` to confirm `export_ready` is added.  

3. **Install Print Component**:  
   - Execute `install_print` to produce `print_ready`.  
   - Verify `print_ready` is now in `available_outputs`.  

4. **Submit Installation**:  
   - Call `submit_installation` only when both `export_ready` and `print_ready` are present in `available_outputs`.  

## Cautions
- **Prerequisite Validation**: Ensure no hidden dependencies (e.g., `layout_ready` for `export_ready`) are missing.  
- **Work Unit Limits**: Use 2 calls for installations and 1 for submission, leaving 10 work units and 11 calls remaining.  
- **Avoid Redundancy**: Do not install components already in `starting_stock` (e.g., `font_ready`) to prevent image voidance.  
- **Submission Timing**: Submit only after both required outputs are confirmed ready.  

Current observations and environment feedback always override this skill.