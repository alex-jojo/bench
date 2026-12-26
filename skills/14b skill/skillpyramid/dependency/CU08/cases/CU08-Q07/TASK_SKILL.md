# Export and Print Installation with Minimal Calls

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export and Print components on a workstation with no pre-installed components, using the fewest possible calls while avoiding image voiding.

## Possible Strategies
Install required components in optimal order using dependency checks to avoid image voiding, then submit when both outputs are ready.

## Retrieved Lessons
- **component-installation-hierarchical-dependency-workflow**: Enforces strict dependency verification to prevent image voiding
- **component-installation-prerequisite-dependencies**: Emphasizes sequential prerequisite fulfillment
- **dependency-cu08-cu08-r01**: Confirms Export installation is valid when runtime_ready is present
- **dependency-cu08-cu08-r02**: Highlights risks of missing prerequisites for Export installation

## Execution Checklist
1. **Inspect** available_outputs to confirm no components are pre-installed
2. **Install Export** using `install_export` if not already ready
3. **Install Print** using `install_print` if not already ready
4. **Verify** both `export_ready` and `print_ready` are present in available_outputs
5. **Submit** using `submit_installation` when both required outputs are confirmed

## Cautions
- Must verify no dependencies exist between components before parallel installation
- Installing components with missing prerequisites will permanently void the image
- Work units are consumed during installation attempts
- If `install_export` fails due to missing prerequisites, investigate required dependencies before retrying

Current observations and environment feedback always override this skill.