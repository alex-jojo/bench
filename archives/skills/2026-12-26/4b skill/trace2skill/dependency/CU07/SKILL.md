---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

Follow these principles: 1) Install components in dependency order (Runtime → Font → Glyph → Layout → Export → PDF → Preview → Print → Raster → Screen → Text), 2) Verify availability after each install using `inspect`, 3) Submit only when all required outputs are confirmed ready.

### Workflow Steps
1. Start with base components (Font, Glyph, Layout)
2. Install dependencies in order (Text → Preview → Export)
3. After each install, inspect available_outputs to confirm component readiness
4. Submit only when all required outputs (Export) are available

**Key Steps:
1. Always inspect available_outputs before installing any component
2. Verify prerequisite components are installed using `inspect` before proceeding
3. Follow the correct installation order: Runtime → Font → Glyph → Layout → Export → PDF → Preview → Print → Raster → Screen → Text
4. Use `inspect` after each installation to confirm component readiness
5. Never install a component without its prerequisites

**Critical Warning:
Do not install any component if its prerequisites are not already available in available_outputs. This will void the image and end the work order.

Use "inspect" after each install to confirm output readiness. Avoid submitting until all required outputs are present in available_outputs.


## Dependency Order

Install components in sequences that satisfy prerequisites first. For example:
1. Install Layout before Screen
2. Install Runtime before Print
3. Install Raster before Preview

## Reference: Dependency Patterns
Read this reference for verified installation sequences