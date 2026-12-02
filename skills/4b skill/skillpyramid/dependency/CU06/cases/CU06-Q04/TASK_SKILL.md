# Print Ready Installation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Print component to achieve `print_ready` when it is not already available, ensuring all prerequisites are met and submitting the workstation once complete.

## Possible Strategies
1. Inspect the current available outputs to confirm `print_ready` is not already ready.
2. Install the `print_ready` component using the `install_print` tool, as it is the only missing output.
3. Submit the workstation once `print_ready` is confirmed.

## Retrieved Lessons
- **prerequisite-installation-sequence**: Ensures all required dependencies (runtime, glyph, font, text, layout, pdf) are installed in order. These are already available in starting_stock.
- **dependency-cu06-cu06-r14**: Confirms `print_ready` requires `layout_ready`, which is already present in starting_stock.

## Execution Checklist
1. **Inspect** the current available outputs to verify `print_ready` is not already ready.
2. **Install Print** using `install_print` (produces `print_ready`).
3. **Submit** the workstation via `submit_installation` once `print_ready` is confirmed.

## Cautions
- Installing `print_ready` requires `layout_ready` (already available). No additional prerequisites are needed.
- Ensure no redundant installations are performed (e.g., `install_layout` is already complete).
- Submit only when all required outputs (`print_ready`) are confirmed. Invalid actions void the image.

Current observations and environment feedback always override this skill.