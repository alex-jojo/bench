# Export and Print Installation Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install missing Export and Print components on a workstation with prerequisite validation, then submit when both are ready

## Possible Strategies
Install Export and Print components in sequence using the dependency-chain-installation-process, reusing existing components from starting_stock and validating prerequisites through inspection

## Retrieved Lessons
- dependency-cu04-cu04-r14: Print installation requires prerequisite validation through shared dependency process
- dependency-chain-installation-process: Core logic for sequential installation with prerequisite validation

## Execution Checklist
1. Use `inspect` to verify current available_outputs and remaining resources
2. Install `export_ready` via `install_export` if not already present
3. Install `print_ready` via `install_print` after confirming Export is ready
4. Submit via `submit_installation` only when both export_ready and print_ready are explicitly available in available_outputs

## Cautions
- Verify no hidden prerequisites exist for Export/Print installation (e.g., raster_ready or pdf_ready might be required for Print)
- Avoid redundant installations by reusing existing components from starting_stock
- Submit only when both required outputs are explicitly confirmed ready
- Work units are limited (11 available) - prioritize essential installations

Current observations and environment feedback always override this skill.