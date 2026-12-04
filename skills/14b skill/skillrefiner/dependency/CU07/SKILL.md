---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from work-order histories, with explicit emphasis on prerequisite validation and sequence dependencies. Components must be installed in an order where all prerequisite components are fully installed and their outputs are available before installing dependent components. Before installing any component, use the inspect tool to confirm all required prerequisites are present in available_outputs. Verify incremental output readiness after each installation step to ensure valid sequence progression. Immediately submit the work order when any required output is achieved, without attempting further installations unless explicitly required by dependencies.

## Processing Rules
1. **Core Sequence**: Install components in the sequence Runtime → Glyph → Font → Text → Layout → Raster → [target-specific component] to ensure prerequisite readiness for specialized outputs like Export, Print, or PDF.
2. **Runtime Dependency**: Runtime must be installed before Glyph and Font components.
3. **Prerequisite Validation**: Before installing any component, inspect available_outputs to confirm dependencies are met (e.g., raster_ready required for PDF/Preview/Print).
4. **Submission Guardrail**: Submit immediately when required outputs are satisfied; avoid redundant installations.
5. **Explicit Dependencies**: 
   - install_pdf requires raster_ready in addition to runtime_ready, glyph_ready, and font_ready.
   - Preview/Print require raster_ready and layout_ready as prerequisites.