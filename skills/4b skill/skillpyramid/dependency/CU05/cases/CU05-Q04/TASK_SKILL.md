# Install Print for Target Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Print component to achieve the required output `print_ready` when it is the only missing component.

## Possible Strategies
Install the `install_print` tool directly since `print_ready` is the only missing required output. No dependencies are needed as the starting stock does not include it.

## Retrieved Lessons
- **dependency-cu05-cu05-r13**: Installing components in sequence when dependencies are explicitly defined.
- **sequential-component-dependency-chain**: Use hierarchical installation order when dependencies are known, but skip irrelevant steps when not required.

## Execution Checklist
1. **Inspect the current state** to confirm `print_ready` is not already available (as per starting stock).
2. **Install the Print component** using `install_print` to produce `print_ready`.
3. **Submit the workstation** using `submit_installation` once `print_ready` is confirmed in `available_outputs`.

## Cautions
- Do not install any components already ready (e.g., `runtime_ready`, `font_ready`) as it voids the image.
- Ensure no unnecessary components are installed, as this could trigger a `candidate_void` error.
- Submit only when all requested outputs (`print_ready`) are confirmed ready.

Current observations and environment feedback always override this skill.