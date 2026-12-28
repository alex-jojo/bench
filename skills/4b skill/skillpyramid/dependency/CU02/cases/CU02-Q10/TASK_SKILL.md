# Preview Installation Task

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Preview component to achieve the target output `preview_ready`, leveraging existing components in the starting stock.

## Possible Strategies
1. **Inspect the current state** to confirm `preview_ready` is not already present.
2. **Install the Preview component** using the `install_preview` tool if it is missing.
3. **Submit the workstation** once `preview_ready` is confirmed.

## Retrieved Lessons
- **Component Installation with Dependency Chains**: Ensure installations follow valid sequences, but in this case, no dependencies are required for `preview_ready`.
- **Single-Use Installation Rules**: Avoid reinstalling components already ready; install only missing components.

## Execution Checklist
1. **Inspect** the available outputs to verify `preview_ready` is not already present.
2. **Install Preview** using `install_preview` if it is missing (confirmed via inspection).
3. **Submit** the workstation using `submit_installation` once `preview_ready` is achieved.

## Cautions
- **Prerequisite Check**: Ensure no prerequisites are missing for `install_preview` (none are required in this scenario).
- **Avoid Redundant Installations**: Do not install components already present in the starting stock (e.g., `export_ready`, `font_ready`).
- **Submit Only When Ready**: Submit the workstation exclusively when `preview_ready` is confirmed, adhering to the single-use installation rule.

Current observations and environment feedback always override this skill.