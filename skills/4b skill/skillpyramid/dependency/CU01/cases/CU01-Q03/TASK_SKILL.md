# Install Print for Ready

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Achieve `print_ready` by installing the Print component if it is not already present in the starting stock, then submit the work order.

## Possible Strategies
1. **Inspect** the current available outputs to confirm if `print_ready` is already present.
2. If `print_ready` is missing, install the `install_print` tool to achieve it.
3. Submit the work order once `print_ready` is confirmed.

## Retrieved Lessons
- **dependency-cu01-cu01-r13**: Use a sequential installation pattern for `print_ready`, ensuring no redundant installations.
- **dependency-cu01-cu01-r05**: Verify that prerequisite components (e.g., `runtime`, `glyph`) are already installed to avoid voiding the image.
- **dependency-cu01-cu01-r16**: Focus on target-oriented installation, avoiding unnecessary steps.

## Execution Checklist
1. **Inspect** the available_outputs to confirm if `print_ready` is already present.
2. If `print_ready` is not present:
   - Call `install_print` to install the Print component.
3. **Submit** the work order once `print_ready` is confirmed in `available_outputs`.

## Cautions
- **Avoid redundant installations**: Do not install components already present in the starting stock (e.g., `glyph_ready`, `runtime_ready`).
- **Check work units**: Ensure sufficient work units are available for the installation.
- **Single-use rule**: Installing a component that is already ready voids the image. Confirm `print_ready` is missing before installation.
- **Submission**: Submit only when all required outputs (`print_ready`) are confirmed.

Current observations and environment feedback always override this skill.