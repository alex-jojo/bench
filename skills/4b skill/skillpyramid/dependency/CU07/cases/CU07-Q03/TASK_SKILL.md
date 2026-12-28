# Install Print for Target

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Achieve print_ready by installing the Print component when glyph_ready and runtime_ready are already present, following the required installation workflow.

## Possible Strategies
1. Confirm that print_ready is not already available via inspection.
2. Install the Print component using the install_print tool.
3. Submit the installation once print_ready is confirmed.

## Retrieved Lessons
- **dependency-cu07-cu07-r13**: Leverages sequential installation patterns for print_ready, ensuring dependencies are met.
- **dependency-cu07-cu07-r10**: Highlights the importance of component dependencies (e.g., runtime and glyph) for successful installation.

## Execution Checklist
1. **Inspect** the current available_outputs to confirm print_ready is not already installed.
2. **Install Print** using `install_print` to produce `print_ready`.
3. **Submit** the installation via `submit_installation` once all required outputs are confirmed.

## Cautions
- Ensure no prerequisite components (e.g., runtime, glyph) are missing before installation.
- Avoid redundant installations or missing prerequisites, as this voids the image.
- Submit only when all required outputs (print_ready) are confirmed ready.