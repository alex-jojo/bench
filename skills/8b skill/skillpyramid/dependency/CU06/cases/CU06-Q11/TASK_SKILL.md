# Install Preview and Print Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Preview and Print components on a workstation with existing font, glyph, layout, raster, runtime, screen, and text components, ensuring all prerequisites are met before submission.

## Possible Strategies
1. Validate starting_stock components via inspection to confirm prerequisites for Preview and Print
2. Install Preview and Print components in parallel when dependencies are satisfied
3. Submit installation when both required outputs are ready

## Retrieved Lessons
- Use prerequisite validation to ensure no missing dependencies for Print (requires layout_ready, which is already present)
- Sequential installation is allowed for independent components with validated dependencies
- Work units are limited (11 available), so optimize installation order to avoid resource exhaustion

## Execution Checklist
1. **Inspect Initial State**: 
   - Confirm `available_outputs` contains: font_ready, glyph_ready, layout_ready, raster_ready, runtime_ready, screen_ready, text_ready
   - Verify no missing prerequisites for preview_ready or print_ready

2. **Install Preview Component**:
   - Execute `install_preview` to produce `preview_ready`
   - Confirm `preview_ready` appears in `available_outputs`

3. **Install Print Component**:
   - Execute `install_print` to produce `print_ready`
   - Confirm `print_ready` appears in `available_outputs`

4. **Submit Installation**:
   - Execute `submit_installation` when both `preview_ready` and `print_ready` are in `available_outputs`
   - Ensure remaining work units (11 - 2 = 9) and calls (13 - 4 = 9) are sufficient for submission

## Cautions
- Installing components with missing prerequisites will void the image (e.g., print_ready requires layout_ready, which is already present)
- Work units are limited (11 available): each installation consumes 1 unit
- Remaining calls are limited (13 available): each action costs 1 call
- Submission must occur only when both required outputs are ready to avoid invalid state

Current observations and environment feedback always override this skill.