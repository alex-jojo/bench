# Install Preview and Print Components

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install `preview_ready` and `print_ready` components after confirming `runtime_ready` is available, then submit the workstation for final validation.

## Possible Strategies
1. Verify `runtime_ready` is already present from starting_stock.
2. Install `preview_ready` using `install_preview` tool.
3. Install `print_ready` using `install_print` tool.
4. Submit the work image when both required outputs are confirmed.

## Retrieved Lessons
- **Prerequisite Enforcement**: `runtime_ready` must be available before installing dependent components (as confirmed by starting_stock).
- **Single-Use Constraint**: Avoid reinstalling components already in `starting_stock` (e.g., `font_ready`, `glyph_ready`, `runtime_ready`).
- **Resource Management**: Track work units (11 available) and remaining calls (13) to avoid premature exhaustion.

## Execution Checklist
1. **Confirm Prerequisites**:  
   - Check `available_outputs` contains `runtime_ready` (already in starting_stock).  
   - Ensure no duplicate installations of existing components (`font_ready`, `glyph_ready`, `runtime_ready`).  

2. **Install Missing Components**:  
   - Use `install_preview` to install `preview_ready`.  
   - Use `install_print` to install `print_ready`.  

3. **Verify Installation**:  
   - Inspect `available_outputs` to confirm `preview_ready` and `print_ready` are added.  

4. **Submit Work Order**:  
   - Use `submit_installation` when both `preview_ready` and `print_ready` are in `available_outputs`.  

## Cautions
- **No Redundant Installs**: Skip `install_runtime` as `runtime_ready` is already present.  
- **Work Unit Limits**: Each installation consumes 1 work unit; ensure remaining_work_units ≥ 2 for this workflow.  
- **Submission Only When Ready**: Submit only after both required outputs are confirmed in `available_outputs`.  
- **No Intermediate Dependencies**: This workflow assumes no additional prerequisites for `preview_ready` or `print_ready` beyond `runtime_ready`.  

Current observations and environment feedback always override this skill.