---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience, with explicit validation rules to prevent image voiding.

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from work-order histories, prioritizing dependency validation and immediate submission when required outputs are ready.

## Rules
1. **Dependency Chain**: Install components in this strict sequence: Runtime → Glyph → Font → Text → [target component]. Specialized components (Raster, Screen, PDF, Export) require all prior foundational components to be explicitly ready.
2. **Pre-Installation Inspection**: Before installing any component, use the 'inspect' tool to verify all documented prerequisites in available_outputs. This includes implicit dependencies inferred from cluster patterns (e.g., PDF requires layout_ready and raster_ready beyond runtime/font/glyph).
3. **No Redundant Installs**: Skip components already marked as ready in available_outputs. Installing already-ready components voids the image.
4. **Immediate Submission**: Submit immediately when all requested outputs are confirmed ready through inspection. No further installations are permitted after submission becomes possible.
5. **Prerequisite Documentation**: Tool descriptions now include explicit prerequisites (e.g., install_pdf requires layout_ready and raster_ready in addition to runtime, font, and glyph).