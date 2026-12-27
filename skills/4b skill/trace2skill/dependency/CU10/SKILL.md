---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

Check available_outputs for prerequisites before installing any component. Reuse already-ready outputs to meet required_output. Avoid reinstalling components that are already ready. Always inspect available_outputs before installing any component. Verify all prerequisites for each installation using `inspect`. Leverage pre-installed components (e.g., runtime_ready) to avoid redundant installations. Follow dependency chains: font_ready → glyph_ready → PDF.

Follow this installation sequence: install_runtime → install_glyph → install_font → install_text → install_raster → install_print → install_layout → install_screen → install_preview. Verify each component's readiness with `inspect` before proceeding. Submit only when all required outputs (e.g., raster_ready, preview_ready) are confirmed available.

Use references/dependency-checks.md for detailed dependency validation patterns. This file explains how to systematically verify prerequisites before installation.


## Dependency Validation

Use references/dependency-checks.md for detailed dependency validation patterns. This file explains how to systematically verify prerequisites before installation.