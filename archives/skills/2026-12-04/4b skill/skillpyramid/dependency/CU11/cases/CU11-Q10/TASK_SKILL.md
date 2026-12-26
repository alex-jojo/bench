# Install Preview for Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Preview component to achieve the required output `preview_ready` when it is not already available on the workstation.

## Possible Strategies
1. **Inspect Current State**: Verify that `preview_ready` is not already in `available_outputs`.
2. **Install Preview**: Use the `install_preview` tool to install the Preview component.
3. **Submit Installation**: Once `preview_ready` is confirmed in `available_outputs`, submit the work order.

## Retrieved Lessons
- **Dependency-Driven Installation**: Ensure no prerequisites are missing before installing Preview (though no explicit dependencies are specified in the task context).
- **Single-Use Installation**: Reinstalling a component that is already ready voids the image, so confirm Preview is not already installed.
- **Submission Condition**: Submit only when `preview_ready` is explicitly available in `available_outputs`.

## Execution Checklist
1. **Inspect**: Confirm `preview_ready` is not in `available_outputs` (it is not, as per starting_stock).
2. **Install Preview**: Execute `install_preview` to produce `preview_ready`.
3. **Submit**: Use `submit_installation` once `preview_ready` is confirmed in `available_outputs`.

## Cautions
- **Prerequisite Check**: While no explicit dependencies are specified for Preview, ensure no hidden prerequisites are missing (e.g., `runtime_ready` or `layout_ready` might be implied).
- **Single-Use Rule**: Installing Preview again after it is ready will void the image, so install only once.
- **Resource Management**: Install Preview within remaining work units and calls (11 work units, 13 calls available).

Current observations and environment feedback always override this skill.