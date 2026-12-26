# Preview and Print Installation Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the `preview_ready` and `print_ready` components for a workstation when they are the only missing outputs, using minimal calls and work units.

## Possible Strategies
1. Inspect the current state to confirm missing components.
2. Install Preview and Print components in sequence.
3. Submit when both required outputs are ready.

## Retrieved Lessons
- **layout-installation-with-dependency-chain**: Validates prerequisites before installation, ensuring no missing dependencies.
- **dependency-cu06-cu06-r19**: Uses sequential validation for text installation, ensuring dependencies are met before proceeding.
- **dependency-cu06-cu06-r18**: Delegates dependency validation to a shared process, ensuring proper installation order.

## Execution Checklist
1. **Inspect** the current `available_outputs` to confirm `preview_ready` and `print_ready` are not already present.
2. **Install Preview** using `install_preview` (consumes 1 work unit).
3. **Install Print** using `install_print` (consumes 1 work unit).
4. **Submit Installation** via `submit_installation` when both `preview_ready` and `print_ready` are confirmed in `available_outputs`.

## Cautions
- Avoid installing components with unmet dependencies (e.g., if Preview or Print require runtime or layout, ensure they are already present).
- Monitor work unit consumption to avoid exhausting resources during installation.
- Verify `starting_stock` contents before installation to prevent redundant actions.

Current observations and environment feedback always override this skill.