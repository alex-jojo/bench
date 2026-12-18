# Print Ready Installation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Print component to achieve the `print_ready` output when all prerequisites are already satisfied in the starting stock.

## Possible Strategies
1. Verify that `print_ready` is not already available in `available_outputs`
2. Install the Print component using the dedicated `install_print` tool
3. Submit the completed installation once all required outputs are ready

## Retrieved Lessons
- **dependency-cu06-cu06-r13**: Requires sequential installation of components up to `print_ready` through the validated dependency chain
- **sequential-component-installation**: Ensures prerequisite components are installed in the correct sequence
- **dependency-cu06-cu06-r16**: Confirms `raster_ready` is installed before dependent components like Print
- **dependency-cu06-cu06-r14**: Validates full dependency chain up to `layout_ready` before installing Print

## Execution Checklist
1. **Inspect** current available_outputs to confirm `print_ready` is not already present
2. **Install Print** using `install_print` tool (produces `print_ready`)
3. **Submit installation** via `submit_installation` when all required outputs are ready

## Cautions
- Assumes starting_stock includes all required prerequisites (runtime → glyph → font → text → layout → raster)
- No work unit constraints in this scenario
- Direct installation of Print without intermediate steps
- Installing with missing prerequisites voids the image

Current observations and environment feedback always override this skill.