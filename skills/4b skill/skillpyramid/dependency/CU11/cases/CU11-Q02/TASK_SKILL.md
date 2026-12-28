# Export Readiness Orchestration

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export component to achieve `export_ready` with minimal calls, leveraging pre-installed components and single-use installation constraints.

## Possible Strategies
1. Confirm `export_ready` is not already available in `available_outputs`.
2. Install the `install_export` tool to produce `export_ready`.
3. Submit the work order once `export_ready` is confirmed.

## Retrieved Lessons
- **component-installation-dependency-sequence-management**: Install only necessary components with no implied dependencies here.
- **dependency-cu11-cu11-r12**: Prioritize installing `export_ready` directly when no prerequisites are missing.

## Execution Checklist
- **Inspect**: Verify `export_ready` is not in `available_outputs` (confirmed via starting_stock).
- **Install**: Execute `install_export` to produce `export_ready`.
- **Submit**: Use `submit_installation` when `export_ready` is confirmed ready.

## Cautions
- Avoid installing components already ready (e.g., `runtime_ready` is pre-installed but not needed here).
- Ensure no missing prerequisites for `install_export` (none required per starting_stock).
- Submit only when all requested outputs (`export_ready`) are confirmed ready.

Current observations and environment feedback always override this skill.