# Print Installation with Prerequisite Validation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the `install_print` tool to produce `print_ready`, with prerequisite validation to ensure dependency order and avoid irreversible failures.

## Possible Strategies
1. Inspect available outputs to confirm prerequisites for `print_ready`.
2. Install missing dependencies if required.
3. Install `print_ready` after validating prerequisites.
4. Submit the completed installation.

## Retrieved Lessons
- **Prerequisite Validation**: Use `inspect` to confirm all dependencies before installation (as seen in `dependency-cu09-cu09-r06` and `dependency-cu09-cu09-r16`).
- **Single-Use Installation**: Avoid installing components that are already ready or missing prerequisites (as per `dependency-cu09-cu09-r08`).
- **Resource Management**: Track work units and remaining calls to ensure efficient use (as in `dependency-cu09-cu09-r09`).

## Execution Checklist
1. **Inspect Available Outputs**:  
   - Use `inspect` to verify `available_outputs` includes all prerequisites for `print_ready`.  
   - Check if `layout_ready`, `font_ready`, `glyph_ready`, and `runtime_ready` are present (common dependencies from starting stock).  

2. **Validate Prerequisites**:  
   - If any prerequisites are missing (e.g., `text_ready`), install them first.  
   - Reuse `validate-component-prerequisites` logic to ensure dependencies are met.  

3. **Install Print Component**:  
   - Execute `install_print` to produce `print_ready`.  
   - Ensure no missing prerequisites trigger an irreversible failure.  

4. **Submit Installation**:  
   - Use `submit_installation` once `print_ready` is confirmed in `available_outputs`.  
   - Verify all required outputs are ready before submission.  

## Cautions
- **Missing Prerequisites**: Installing `print_ready` without required components (e.g., `layout_ready`) will void the image.  
- **Work Unit Limits**: Ensure sufficient work units (11 available) for installation steps.  
- **Independent Installations**: Avoid redundant installs of already-ready components (e.g., `font_ready`).  

Current observations and environment feedback always override this skill.