---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Component upgrade skill
## Learning objective
Install components in a mandatory sequence (Runtime → Glyph → Font → Layout → PDF) as foundational prerequisites, verify dependencies via inspection before installation, and submit immediately after achieving required outputs without installing unnecessary components.

## Rules
1. **Foundational Sequence**: Runtime must be installed first, followed by Glyph, Font, Layout, and PDF in this exact order to enable dependent components.
2. **Prerequisite Verification**: Before installing any component, use the inspect tool to confirm all prerequisites in episode_completed_operations and available_outputs are explicitly satisfied.
3. **Target Component Timing**: Install target-specific components (Export/Print/Raster) only after completing the foundational sequence (Runtime → PDF).
4. **Submission Discipline**: Submit immediately when all requested outputs are ready; avoid installing additional components after achieving required_output unless dependencies require it.