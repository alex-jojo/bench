# Export and Print Installation Optimization

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export and Print components on a workstation with no pre-installed outputs, ensuring minimal resource usage and successful submission.

## Possible Strategies
Directly install Export and Print components since the starting stock indicates no prior installations, then submit when both are ready. Verify no dependencies exist before installation to avoid irreversible image voiding.

## Retrieved Lessons
- **component-installation-prerequisite-management**: Suggests checking for dependencies before installation, even if not explicitly listed.
- **dependency-cu09-cu09-r06**: Confirms that Print is a required output but does not specify its dependencies.
- **dependency-cu09-cu09-r13**: Indicates Print may have dependencies, but this case assumes no prerequisites are present.

## Execution Checklist
1. **Inspect** the current `available_outputs` and `remaining_resources` to confirm no components are pre-installed.
2. **Install Export** using `install_export` to produce `export_ready`.
3. **Install Print** using `install_print` to produce `print_ready`.
4. **Submit** using `submit_installation` only when both `export_ready` and `print_ready` are confirmed in `available_outputs`.

## Cautions
- Installing components with unmet prerequisites may void the image permanently. Always verify no dependencies exist before installation.
- If `install_print` fails due to missing prerequisites, inspect for required components (e.g., `raster_ready`, `export_ready`) and install them first.
- Reuse existing outputs if available to conserve work units and avoid redundant installations.

Current observations and environment feedback always override this skill.