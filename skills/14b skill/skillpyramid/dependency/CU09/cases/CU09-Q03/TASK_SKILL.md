# Print Installation Dependency Check

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Print component (print_ready) when prerequisites are satisfied, using minimal calls and work units.

## Possible Strategies
Verify runtime_ready is present as prerequisite, install Print if missing, submit when print_ready is achieved. Reuse existing outputs to conserve work units.

## Retrieved Lessons
- **component-installation-prerequisite-management**: Ensures dependencies are resolved before installing target components.
- **dependency-cu09-cu09-r06**: Confirms the need to validate prerequisites before installation to avoid irreversible failures.

## Execution Checklist
1. **Inspect** available_outputs to confirm runtime_ready is already present in starting_stock.
2. **Install Print** component (install_print) if print_ready is not already present.
3. **Submit** the work image when print_ready is confirmed in available_outputs.

## Cautions
- Installing Print without required prerequisites will void the image. Must confirm runtime_ready is present before installation.
- Limited work units (11 available) require efficient execution. Avoid speculative installations.
- If installation fails, it may indicate unmet prerequisites not explicitly documented in this skill. Reinspect available_outputs and consider additional dependencies.

Current observations and environment feedback always override this skill.