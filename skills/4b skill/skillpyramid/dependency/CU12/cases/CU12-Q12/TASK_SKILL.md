# Submit Preview and Print Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Submit the workstation once Preview and Print components are confirmed as ready, leveraging pre-installed outputs from the starting stock.

## Possible Strategies
1. Confirm via `inspect` that `preview_ready` and `print_ready` are already in `available_outputs`.
2. Use `submit_installation` to finalize the work order, as no additional installations are required.

## Retrieved Lessons
- **Pre-installed outputs**: The starting stock already includes `preview_ready` and `print_ready`, eliminating the need for installation.
- **Single-use installation**: Installing already-ready components voids the image, so verification is critical.
- **Submission trigger**: Submit only when all required outputs are confirmed as ready.

## Execution Checklist
1. **Inspect current state**: Use `inspect` to verify `preview_ready` and `print_ready` are present in `available_outputs`.
2. **Submit**: Execute `submit_installation` to end the work order, as no further actions are needed.

## Cautions
- **No redundant installations**: Attempting to install `preview` or `print` again would void the image. Only use `inspect` to confirm readiness.
- **Environment feedback**: Current observations override any pre-defined steps. If `preview_ready` or `print_ready` are missing, additional installations may be required.
- **Work unit constraints**: Submission does not consume work units, so no resource management is needed here.

Current observations and environment feedback always override this skill.