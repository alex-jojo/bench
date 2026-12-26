# Export and Print Installation Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export and Print components on a workstation with no preloaded outputs, ensuring minimal calls and valid installation order.

## Possible Strategies
Install required components in sequence, leveraging no dependencies and starting from a clean state. Verify readiness after each installation step.

## Retrieved Lessons
- **component-installation-dependency-management**: Ensures valid installation order and reuse of existing outputs (though none exist here).
- **dependency-cu04-cu04-r13**: Highlights Print installation requirements and dependency handling, suggesting potential intermediate steps may be necessary.

## Execution Checklist
1. **Inspect** to confirm no existing outputs in `available_outputs` (starting_stock is empty).
2. **Install Export** component using `install_export` (produces `export_ready`).
3. **Inspect** again to confirm `export_ready` is present and no hidden dependencies were violated.
4. **Install Print** component using `install_print` (produces `print_ready`).
5. **Inspect** to confirm both `export_ready` and `print_ready` are present.
6. **Submit** via `submit_installation` when both required outputs are explicitly ready.

## Cautions
- Avoid installing unnecessary components to conserve work units.
- Ensure no hidden dependencies exist between Export/Print and other components (inspect after each installation).
- Submit only when both required outputs are explicitly ready in `available_outputs`.

Current observations and environment feedback always override this skill.