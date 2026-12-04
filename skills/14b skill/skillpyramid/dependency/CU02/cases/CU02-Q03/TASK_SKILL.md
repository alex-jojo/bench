# Print Installation with Prerequisites

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Print component (`print_ready`) on a workstation where `glyph_ready` and `runtime_ready` are already present, ensuring no missing prerequisites and minimizing calls.

## Possible Strategies
1. Verify that `glyph_ready` and `runtime_ready` are present in the starting stock.
2. Directly install `print_ready` if no additional prerequisites are required.
3. Submit the installation once `print_ready` is achieved.

## Retrieved Lessons
- **dependency-cu02-cu02-r14**: Print installation requires confirming existing glyph/runtime status and ensuring no missing dependencies.
- **core-installation-prerequisites**: Foundational components (`runtime`, `glyph`, etc.) must be verified before higher-level installations, though this task already includes `runtime_ready` and `glyph_ready`.

## Execution Checklist
1. **Inspect** the current `available_outputs` to confirm `glyph_ready` and `runtime_ready` are already present.
2. **Install Print** using `install_print` if no additional prerequisites are required (based on tool descriptions and starting stock).
3. **Submit** the installation using `submit_installation` once `print_ready` is confirmed in `available_outputs`.

## Cautions
- Installing `print_ready` with missing prerequisites (e.g., if `layout_ready` or others are required) will void the image.
- Ensure `glyph_ready` and `runtime_ready` are sufficient for `print_ready` (no evidence suggests additional dependencies in this task).
- Minimize calls by avoiding redundant installations (e.g., do not reinstall `glyph` or `runtime`).

Current observations and environment feedback always override this skill.