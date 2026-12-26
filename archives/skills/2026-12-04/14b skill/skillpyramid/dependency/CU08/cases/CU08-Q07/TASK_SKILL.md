# Export and Print Installation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export and Print components on a workstation with no preloaded outputs, ensuring minimal calls and valid dependencies to achieve export_ready AND print_ready.

## Possible Strategies
Install required components in sequence, validate prerequisites via inspection, and submit once both export_ready and print_ready are achieved. Prioritize work unit efficiency by avoiding redundant installations.

## Retrieved Lessons
- **component-installation-prerequisite-management**: Ensures sequential dependency checks to avoid image voiding.
- **prerequisite-validation-sequential-dependency-management**: Validates component readiness before installation.
- **print-installation-prerequisite-check**: Confirms Print's dependencies are satisfied.

## Execution Checklist
1. **Inspect** the current image to confirm no components are already ready and to verify resource availability (work_units: 11, release_candidates: 1, base_worksheets: 1).
2. **Install Export** using `install_export` to produce `export_ready`.
3. **Install Print** using `install_print` to produce `print_ready`.
4. **Submit** using `submit_installation` when both `export_ready` and `print_ready` are present in `available_outputs`.

## Cautions
- Installing components with missing prerequisites voids the image; inspect first if dependencies are unclear.
- Prioritize work unit efficiency by avoiding redundant installations (e.g., reinstalling `runtime_ready` if already present).
- If `install_print` fails due to missing prerequisites, use the shared prerequisite validation process to identify and resolve dependencies before retrying.

Current observations and environment feedback always override this skill.