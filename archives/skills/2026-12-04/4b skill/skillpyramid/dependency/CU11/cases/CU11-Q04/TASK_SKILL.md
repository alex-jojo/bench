# Install Print for Ready Use

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Print component to achieve `print_ready` and submit the work order when all required outputs are confirmed.

## Possible Strategies
1. **Inspect Current State**: Verify that `print_ready` is not already available.
2. **Install Missing Component**: Install the `install_print` tool to achieve `print_ready`.
3. **Submit When Ready**: Confirm `print_ready` is present in `available_outputs` and submit the work order.

## Retrieved Lessons
- **Dependency Validation**: Ensure all prerequisites for `install_print` are already installed (e.g., `runtime_ready`, `font_ready`, `text_ready`, etc.).
- **Single-Use Installations**: Reinstalling a component that is already ready voids the image. Only install missing components.

## Execution Checklist
1. **Inspect** the current outputs to confirm `print_ready` is missing.
2. **Install Print**: Use `install_print` to produce `print_ready`.
3. **Submit**: Use `submit_installation` when `print_ready` is confirmed in `available_outputs`.

## Cautions
- Do not reinstall components that are already ready, as this voids the image.
- Ensure only missing components are installed to avoid irreversible failure.
- Submit only when all requested outputs (`print_ready`) are explicitly present in `available_outputs`.

Current observations and environment feedback always override this skill.