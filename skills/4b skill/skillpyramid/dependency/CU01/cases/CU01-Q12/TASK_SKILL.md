# Confirm Preview and Print Readiness

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Verify that Preview and Print components are already ready for use in the workstation, allowing immediate submission of the work order.

## Possible Strategies
1. Inspect the current state of available outputs to confirm readiness of `preview_ready` and `print_ready`.
2. Leverage pre-installed components from `starting_stock` to avoid unnecessary installations.
3. Submit the work order once both required outputs are confirmed as ready.

## Retrieved Lessons
- **dependency-cu01-cu01-r13**: Confirms that `print_ready` is achievable through sequential installations, but in this case, it is already pre-installed.
- **dependency-cu01-cu01-r18**: Emphasizes verifying prerequisites before installation, but no installation is needed here.

## Execution Checklist
1. **Inspect** available_outputs to confirm `preview_ready` and `print_ready` are present in `starting_stock`.
2. **Submit** the work order via `submit_installation` when both required outputs are confirmed as ready.

## Cautions
- Do not attempt to install already-ready components (e.g., `preview_ready`, `print_ready`), as this would void the image.
- Ensure no missing prerequisites exist for the required outputs before submission.
- The task is complete once both `preview_ready` and `print_ready` are confirmed in `available_outputs`.

Current observations and environment feedback always override this skill.