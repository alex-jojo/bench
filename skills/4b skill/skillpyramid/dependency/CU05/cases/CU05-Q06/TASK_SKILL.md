# Install Export, Preview, and Print Components

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export, Preview, and Print components in any order to achieve the required outputs `export_ready`, `preview_ready`, and `print_ready`.

## Possible Strategies
1. **Inspect the current state** to confirm no prerequisites are missing.
2. **Install the required components** in any order (as they are independent).
3. **Verify each installation** to ensure the output is ready.
4. **Submit the work image** only when all three outputs are confirmed.

## Retrieved Lessons
- **sequential-component-dependency-chain**: Install components in any order as they are independent.
- **dependency-cu05-cu05-r07**: Confirm required outputs are ready before submission.

## Execution Checklist
1. **Inspect** the current state to check available outputs and resources.
2. **Install Export** using `install_export` if not already ready.
3. **Install Preview** using `install_preview` if not already ready.
4. **Install Print** using `install_print` if not already ready.
5. **Verify** that `export_ready`, `preview_ready`, and `print_ready` are all present in `available_outputs`.
6. **Submit** using `submit_installation` when all required outputs are confirmed.

## Cautions
- Ensure no prerequisites are missing for any component.
- Verify that work units and release candidates are sufficient for three installations.
- Do not install components already ready or with missing prerequisites.
- Submit only when all requested outputs are confirmed.