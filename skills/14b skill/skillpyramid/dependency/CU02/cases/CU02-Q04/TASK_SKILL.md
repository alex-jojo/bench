# Print Installation with Runtime Prerequisite

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Print component (print_ready) when the foundational Runtime, Glyph, and Raster components are already available in the starting stock.

## Possible Strategies
1. Confirm that runtime_ready, glyph_ready, and raster_ready are present in starting_stock.
2. Directly install Print component using install_print if print_ready is not already available.
3. Submit the work order immediately after achieving print_ready.

## Retrieved Lessons
- **runtime-installation-prerequisite**: Confirms that Runtime is foundational for all component installations and is already present in starting_stock.
- **dependency-cu02-cu02-r13**: Establishes that Print requires Runtime, Glyph, and Raster as prerequisites, all of which are available in starting_stock.
- **dependency-cu02-cu02-r08**: Demonstrates that installing only required components (Print) without unnecessary dependencies minimizes risk and resource use.

## Execution Checklist
1. [Inspect] Confirm that runtime_ready, glyph_ready, and raster_ready are available in starting_stock (no action needed as per initial observation).
2. [Install Print] Execute `install_print` to produce `print_ready` if it is not already available.
3. [Submit] Use `submit_installation` when `print_ready` is confirmed as available.

## Cautions
- Do not reinstall Runtime, Glyph, or Raster as they are already present in starting_stock.
- Avoid installing unrelated components (e.g., Font, Layout) that are not required for the task.
- Submit immediately when `print_ready` is achieved to prevent unnecessary work unit expenditure.

Current observations and environment feedback always override this skill.