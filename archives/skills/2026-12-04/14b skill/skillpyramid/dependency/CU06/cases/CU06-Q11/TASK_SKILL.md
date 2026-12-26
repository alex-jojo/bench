# Preview and Print Installation Sequencer

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Preview and Print components on a workstation with preloaded dependencies (font, glyph, layout, raster, runtime, screen, text) while minimizing calls and ensuring valid installation order.

## Possible Strategies
1. **Sequential Installation**: Install Preview first, then Print, leveraging existing dependencies from starting_stock.
2. **Immediate Submission**: Submit immediately after achieving both required outputs to minimize calls.
3. **Dependency Verification**: Confirm prerequisites are met before installation using inspect tool.

## Retrieved Lessons
- **Install Required Dependencies in Sequence and Submit Immediately Upon Completion** (dependency-cu06-cu06-r20): Avoid extraneous installations and submit immediately after achieving required outputs.
- **Sequential Prerequisite Fulfillment and Immediate Submission** (sequential-prerequisite-fulfillment-and-immediate-submission-for-component-installation): Install prerequisites in order and submit immediately.
- **Component Installation Dependency Chain** (component-installation-dependency-chain): Ensure prerequisites are met before installation to avoid image voiding.

## Execution Checklist
1. **Inspect Current State**: Use `inspect` to confirm available_outputs and remaining resources.
2. **Install Preview**:
   - If `preview_ready` is not in available_outputs, execute `install_preview`.
   - Verify `preview_ready` is added to available_outputs.
3. **Install Print**:
   - If `print_ready` is not in available_outputs, execute `install_print`.
   - Verify `print_ready` is added to available_outputs.
4. **Submit Installation**:
   - Use `submit_installation` only when both `preview_ready` and `print_ready` are confirmed in available_outputs.

## Cautions
- **Avoid Redundant Installations**: Do not reinstall components already present in starting_stock (font, glyph, layout, raster, runtime, screen, text).
- **Verify Prerequisites**: Ensure `layout_ready` and `raster_ready` (from starting_stock) are prerequisites for `print_ready` before installation.
- **Work Unit Management**: Confirm sufficient work_units (11 available) for installation attempts.
- **Submit Immediately**: Delaying submission after achieving required outputs risks unnecessary calls or invalid actions.

Current observations and environment feedback always override this skill.