# Export and Print Installation Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export and Print components on a workstation with no pre-existing outputs, minimizing calls and ensuring all prerequisites are met.

## Possible Strategies
1. Verify no prerequisites are missing for Export and Print using inspection
2. Install Export component directly if no prerequisites exist
3. Install Print component directly if no prerequisites exist
4. Submit installation when both outputs are ready

## Retrieved Lessons
- **component-installation-dependency-management**: Always verify prerequisites before installing components to avoid voiding the image
- **dependency-cu10-cu10-r08**: Submit immediately upon achieving required outputs to conserve work units and avoid unnecessary installations

## Execution Checklist
1. **Inspect** available_outputs to confirm no prerequisites are missing for Export and Print
2. If no prerequisites are found:
   - **Install Export** component using `install_export`
   - **Install Print** component using `install_print`
3. **Submit** installation via `submit_installation` only when both `export_ready` and `print_ready` are explicitly present in available_outputs

## Cautions
- Installing components with unmet prerequisites will permanently void the image
- Each installation consumes 1 work unit (ensure sufficient resources remain)
- Do not reinstall components already marked as ready
- Always verify required outputs are explicitly present in available_outputs before submission

Current observations and environment feedback always override this skill.