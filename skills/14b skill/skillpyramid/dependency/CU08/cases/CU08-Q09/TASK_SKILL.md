# Export, Preview, and Print Installation Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export, Preview, and Print components on a workstation with minimal resource expenditure while avoiding irreversible image voiding.

## Possible Strategies
Verify existing state, install missing components in dependency-agnostic order, and submit when all required outputs are ready.

## Retrieved Lessons
- **component-installation-hierarchical-dependency-workflow**: Emphasizes sequential dependency verification to prevent image voiding
- **dependency-cu08-cu08-r04**: Highlights importance of checking existing state before installation
- **component-installation-prerequisite-dependencies**: Recommends verifying dependencies before installation

## Execution Checklist
1. **Inspect** available outputs to confirm export_ready is already present (from starting_stock)
2. **Install Preview** component using `install_preview` if preview_ready is not present
3. **Install Print** component using `install_print` if print_ready is not present
4. **Submit installation** using `submit_installation` when all required outputs (export_ready, preview_ready, print_ready) are confirmed in available_outputs

## Cautions
- Avoid installing components that are already present in starting_stock (e.g., export_ready) as this will void the image
- Confirm resource availability (work_units) before installation attempts
- Do not assume dependencies exist for Preview/Print components unless explicitly stated in tool descriptions
- Submit immediately when all required outputs are satisfied to minimize work unit consumption

Current observations and environment feedback always override this skill.