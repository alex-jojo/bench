# Preview and Print Installation Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the `preview_ready` and `print_ready` components using prerequisite validation, then submit the completed workstation when both outputs are ready.

## Possible Strategies
1. Validate prerequisites for `preview_ready` and `print_ready` using shared dependency checks
2. Install `preview_ready` after confirming all dependencies are met
3. Install `print_ready` after confirming its dependencies are satisfied
4. Submit installation when both required outputs are available

## Retrieved Lessons
- **Prerequisite Validation**: Use `inspect` to verify dependencies before installation (from `component-installation-prerequisite-validation`)
- **Preview Installation**: Follow the sequence in `dependency-cu03-cu03-r11` for prerequisite-aware installation
- **Print Installation**: Use the direct installation pattern from `component-installation-sequence-print-readiness` when no dependencies exist

## Execution Checklist
1. **Inspect Initial State**:  
   - Confirm `available_outputs` contains: `font_ready`, `glyph_ready`, `raster_ready`, `runtime_ready`, `screen_ready` (from starting_stock)  
   - Check `resources.work_units` ≥ 11 and `remaining_calls` ≥ 13  

2. **Install Preview**:  
   - Execute `install_preview` to produce `preview_ready`  
   - Verify `preview_ready` appears in `available_outputs` after installation  

3. **Install Print**:  
   - Execute `install_print` to produce `print_ready`  
   - Confirm `print_ready` is in `available_outputs`  

4. **Submit Installation**:  
   - Call `submit_installation` when both `preview_ready` and `print_ready` are in `available_outputs`  

## Cautions
- **Single-Use Rule**: Installing with missing prerequisites voids the image  
- **Dependency Assumption**: Assumes starting_stock provides all required dependencies for both components  
- **Order Sensitivity**: Install Preview before Print if dependencies exist between them  
- **Resource Limits**: Ensure sufficient work_units (11 available) and calls (13 remaining) for all operations  

Current observations and environment feedback always override this skill.