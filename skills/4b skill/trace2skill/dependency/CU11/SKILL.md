---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

### Key Steps
1. **Inspect first**: Use `inspect` to verify available_outputs and required dependencies before installation.
2. **Install in order**: Follow dependencies (Runtime → Glyph → Font → Layout → PDF → Screen → Preview) to avoid invalid installations.
3. **Submit when ready**: Only submit when all requested outputs (e.g., `preview_ready`) are confirmed via `inspect`.

### Dependency Rules
- Always check prerequisites with `inspect` before installing any component.
- Install components in the specified sequence: `install_runtime` → `install_glyph` → `install_font` → `install_layout` → `install_pdf` → `install_screen` → `install_preview`.
- Verify each installation produces the expected output before proceeding.

### Critical Warnings
- Avoid over-installation that creates unnecessary dependencies
- Always check prerequisites before installation
- Inspect available_outputs after each install to confirm progress
- Submit only when all required outputs are explicitly confirmed as ready

Use this checklist: 1. Inspect available_outputs 2. Install components in the correct order 3. Verify each installation produces the expected output 4. Submit only when all required outputs are explicitly confirmed as ready.
