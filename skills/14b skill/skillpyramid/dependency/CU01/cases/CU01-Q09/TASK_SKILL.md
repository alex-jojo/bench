# Export, Preview, and Print Installation Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Component installation-optimization for achieving export_ready, preview_ready, and print_ready with minimal calls and no irreversible failures.

## Possible Strategies
Validate existing readiness state, install only missing components in dependency-compliant order, and submit when all required outputs are ready.

## Retrieved Lessons
- component-installation-dependency-validation-and-ordering: Provides dependency validation framework and installation ordering principles
- dependency-cu01-cu01-r12: Indicates Preview may depend on Layout (already satisfied)
- dependency-cu01-cu01-r01: Suggests sequential installation order for Export dependencies
- dependency-cu01-cu01-r06: Confirms Glyph requires only Runtime (already satisfied)
- dependency-cu01-cu01-r09: Demonstrates sequential dependency chains for PDF (Layout is already satisfied)

## Execution Checklist
1. **Inspect** available_outputs to confirm current state (export_ready is already present per starting_stock)
2. **Install Preview** if not already ready (requires layout_ready which is already present)
3. **Install Print** if not already ready (no known prerequisites)
4. **Submit** when all required outputs (export_ready, preview_ready, print_ready) are confirmed ready

## Cautions
- Avoid reinstalling already-ready components (export_ready is already present)
- Verify dependencies before installation (Preview requires layout_ready)
- Prioritize minimal call usage by reusing existing outputs
- Submit immediately after achieving target components to avoid unnecessary installations
- Installing components with unmet prerequisites will void the image

Current observations and environment feedback always override this skill.