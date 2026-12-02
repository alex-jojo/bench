# Install Export for Target

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export component to achieve the target output `export_ready` when it is not already present in the starting stock.

## Possible Strategies
Install the `install_export` tool directly, as it is the only required output not present in the starting stock. No dependencies are implied by the task constraints.

## Retrieved Lessons
- **sequential-component-installation-with-dependency-chains**: Install components in a structured sequence to avoid voiding the image. However, since `export_ready` is the only required output, direct installation is sufficient.
- **dependency-cu05-cu05-r01**: The trajectory confirms that installing `install_export` after prerequisite components (e.g., `runtime_ready`, `font_ready`, etc.) is valid, but these are already present in the starting stock.

## Execution Checklist
1. **Inspect Current State**: Use `inspect` to confirm `export_ready` is not already available in `available_outputs`.
2. **Install Export**: Execute `install_export` to produce `export_ready`.
3. **Submit**: Use `submit_installation` once `export_ready` is confirmed in `available_outputs`.

## Cautions
- **Single-Use Rule**: Installing a component that is already ready voids the image. Ensure `export_ready` is not already present.
- **Prerequisite Check**: Although no explicit dependencies are listed for `install_export`, ensure no hidden prerequisites are missing (e.g., `runtime_ready` is already installed).
- **Submit Only When Ready**: Submit only after `export_ready` is explicitly confirmed in `available_outputs`.

Current observations and environment feedback always override this skill.