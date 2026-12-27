# Install Preview and Print for Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Preview and Print components to meet the required outputs, leveraging existing Export readiness and available resources.

## Possible Strategies
1. **Inspect** current outputs to confirm Preview and Print are not already installed.
2. **Install** missing components sequentially, respecting single-use rules and resource constraints.
3. **Submit** once all required outputs (Export, Preview, Print) are confirmed.

## Retrieved Lessons
- **Avoid redundant installations**: Only install components explicitly missing from `available_outputs`.
- **Respect single-use rules**: Installing a ready component voids the image; ensure installations follow prerequisite order.
- **Optimize work units**: Install only necessary components to avoid resource exhaustion.

## Execution Checklist
1. **Inspect** available_outputs to verify `preview_ready` and `print_ready` are not already present.
2. If `preview_ready` is missing:
   - **Install** `install_preview` to produce `preview_ready`.
3. If `print_ready` is missing:
   - **Install** `install_print` to produce `print_ready`.
4. **Submit** using `submit_installation` when all required outputs (`export_ready`, `preview_ready`, `print_ready`) are confirmed in `available_outputs`.

## Cautions
- **Do not install already-ready components**: This voids the image and ends the order.
- **Monitor work units**: Each installation consumes one work unit; ensure sufficient units for required steps.
- **Order flexibility**: Preview and Print can be installed in any order since they have no interdependencies.
- **Environment overrides**: Current observations and feedback always take precedence over this skill’s instructions.