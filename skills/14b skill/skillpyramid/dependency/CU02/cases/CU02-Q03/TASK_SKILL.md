# Print Installation with Runtime Reuse

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Print component (print_ready) when the foundational Runtime component is already available in the starting stock.

## Possible Strategies
1. Verify that `runtime_ready` is available from starting_stock
2. Directly install `print_ready` since no other prerequisites are required
3. Submit when `print_ready` is achieved

## Retrieved Lessons
- **runtime-installation-prerequisite**: Ensures foundational Runtime component is available before any dependent installations
- **dependency-cu02-cu02-r13**: Demonstrates Print installation with Runtime reuse when other prerequisites are already met
- **dependency-cu02-cu02-r08**: Shows installation patterns for components with Runtime dependency

## Execution Checklist
1. Use `inspect` to confirm `runtime_ready` is available in starting_stock
2. Execute `install_print` to produce `print_ready`
3. Use `submit_installation` when `print_ready` is confirmed

## Cautions
- Do not install components with missing prerequisites (e.g., if `print_ready` required additional components not in starting_stock)
- Avoid redundant installations of already available components (e.g., `glyph_ready`, `runtime_ready`)
- Monitor work_units to ensure sufficient resources for installation

Current observations and environment feedback always override this skill.