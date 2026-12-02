# Install Preview for Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Preview component to achieve `preview_ready` when it is missing from the starting stock.

## Possible Strategies
1. **Inspect current state** to confirm `preview_ready` is not already available.
2. **Install Preview** using `install_preview` if it is missing.
3. **Submit** the workstation once `preview_ready` is confirmed.

## Retrieved Lessons
- **Sequential installation logic**: Install components in order to meet dependencies (though Preview appears to have no listed dependencies here).
- **Starting stock check**: Confirm `preview_ready` is not pre-installed (as per the task's starting stock).

## Execution Checklist
1. **Inspect** the current available outputs to verify `preview_ready` is not already present.
2. **Install Preview** using `install_preview` if it is missing from `available_outputs`.
3. **Submit** the workstation via `submit_installation` once `preview_ready` is confirmed.

## Cautions
- Do not install components that are already ready (e.g., `preview_ready` is already in `available_outputs`).
- Ensure work units are available for installation (11 work units are sufficient for this single step).
- Only install `preview_ready` if it is missing from the starting stock. No other components are required for this task.

Current observations and environment feedback always override this skill.