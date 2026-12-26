# Export Component Installation Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export component on a workstation when it is the sole required output and no dependencies are explicitly listed in the task instructions.

## Possible Strategies
Verify starting_stock for pre-installed dependencies, install Export if missing, and submit when ready. Follow hierarchical dependency patterns when applicable.

## Retrieved Lessons
- **component-installation-prerequisite-dependencies**: Confirms the need to verify prerequisites before installation, even when dependencies are not explicitly listed.
- **dependency-cu08-cu08-r04**: Demonstrates valid Font installation after Runtime is present, showing how components can coexist when prerequisites are met.
- **component-installation-hierarchical-dependency-workflow**: Warns against single-use installation risks and emphasizes strict dependency chains when applicable.

## Execution Checklist
1. **Inspect** available_outputs to confirm export_ready is not already present.
2. **Install Export** component using `install_export` if missing, ensuring no prerequisites are unmet.
3. **Submit** using `submit_installation` when export_ready is confirmed in available_outputs.

## Cautions
- Avoid installing Export if dependencies exist but are unconfirmed (e.g., Layout, Raster, Screen).
- Respect the single-use installation rule: reinstallation voids the image.
- Verify no conflicting installations in starting_stock (e.g., duplicate Export installations).

Current observations and environment feedback always override this skill.