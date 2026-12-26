---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Component upgrade skill
## Learning objective
Install components in explicitly defined sequential order: Runtime → Glyph → Font → Text → Layout as foundational prerequisites, followed by specialized components (Export, Print, PDF, Raster). Verify all documented prerequisites for any component via inspection of available_outputs before installation. When dependencies are not explicitly documented, infer required installation order from successful historical sequences (e.g., install Runtime before Glyph and Preview components) to ensure component readiness. Submit only when all required outputs are explicitly ready.

## Key Rules
1. Runtime must be installed first as a foundational prerequisite.
2. Glyph, Font, Text, and Layout must be installed in sequence before installing specialized components.
3. PDF installation requires explicit verification of Layout and Raster prerequisites.
4. All components must be installed in an order that aligns with observed successful sequences.
5. Inspect available_outputs to validate prerequisites before installing any component.