---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

1. Use `inspect` to verify prerequisites for components before installation. Check `available_outputs` and `episode_completed_operations` to infer missing dependencies.
2. Install components in dependency order (Export → Font → Glyph → Layout → PDF → Preview → Print → Raster → Runtime → Screen → Text) to minimize calls and prevent invalid installations.
3. Always inspect available_outputs after each installation to confirm component readiness.
4. Submit only when all required outputs are explicitly ready (e.g., `pdf_ready` in available_outputs).
5. Avoid reinstalling components already marked as ready (e.g., `font_ready`).
6. Check dependencies in reverse order to ensure required outputs are available before installing components that depend on them.
7. Reuse existing outputs (e.g., `glyph_ready`, `font_ready`, `runtime_ready`) to satisfy PDF requirements where possible.
8. Monitor work units during installation planning to avoid resource exhaustion in critical steps.
