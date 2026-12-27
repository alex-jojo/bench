# Print-Ready Installation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Print component to achieve the required output `print_ready` with minimal operations, leveraging pre-installed components and avoiding redundant installations.

## Possible Strategies
1. **Inspect the current state** to confirm `print_ready` is not already available.
2. **Install the Print component** if it is missing.
3. **Submit the workstation** once `print_ready` is confirmed.

## Retrieved Lessons
- **Sequential Component Installation Pattern**: Install components in order, but in this case, `print_ready` is independent and does not require prior installations.
- **Dependency-cu04-cu04-r13**: The trajectory confirms that `print_ready` is achieved via the final install step, and submission is valid when all requested outputs are ready.

## Execution Checklist
1. **Inspect** the current image to verify `print_ready` is not in `available_outputs`.
2. **Install the Print component** using `install_print` if it is not already ready.
3. **Submit** the workstation using `submit_installation` once `print_ready` is confirmed as available.

## Cautions
- Ensure no prerequisites are missing before installing `print_ready`. The starting stock includes `runtime_ready`, which may be a dependency, but the task requires only missing components.
- Avoid redundant installations of already-ready components (e.g., `font_ready`, `glyph_ready`).
- Submit only when all requested outputs (`print_ready`) are confirmed as ready.

Current observations and environment feedback always override this skill.