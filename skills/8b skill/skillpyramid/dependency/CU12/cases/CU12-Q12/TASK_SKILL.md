# Preview and Print Direct Submission Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Submit the work order immediately when both `preview_ready` and `print_ready` are confirmed in the starting stock, as no installations are required.

## Possible Strategies
- Verify `preview_ready` and `print_ready` are present in `available_outputs` using `inspect`.
- Submit the installation directly since both required outputs are already supplied.

## Retrieved Lessons
- **dependency-cu12-cu12-r14**: Print installation requires Preview and Glyph foundation, but both are already supplied, so no action is needed.
- **dependency-cu12-cu12-r11**: Preview readiness depends on Glyph reuse, but it is already in starting stock, confirming no installation is required.
- **General Caution**: Installing already-ready components voids the image, so no installations should occur.

## Execution Checklist
1. **Inspect Available Outputs**: Use `inspect` to confirm `preview_ready` and `print_ready` are in `available_outputs`.  
   - Expected: `preview_ready` and `print_ready` must be explicitly listed in `available_outputs`.  
   - If missing, the task cannot proceed without installation (but this is ruled out by starting_stock).  

2. **Submit Installation**: Execute `submit_installation` to finalize the work order.  
   - Valid only when both `preview_ready` and `print_ready` are confirmed.  

## Cautions
- **No Installation Required**: Avoid using any `install_*` tools, as all required components are already supplied.  
- **Single-Use Constraint**: Submitting with missing prerequisites would void the image, but both required outputs are guaranteed by starting_stock.  
- **Work Unit Efficiency**: No work units are spent, preserving remaining calls for potential future steps (though none are needed).  

Current observations and environment feedback always override this skill.