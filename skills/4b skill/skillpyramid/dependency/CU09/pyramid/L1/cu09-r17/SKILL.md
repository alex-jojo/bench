---
name: dependency-cu09-cu09-r17
description: |
  **Provisional Skill:** Delegates to sequential-component-installation to install components in order for screen_ready
---

# Provisional Skill: Screen Installation Sequence

## Purpose
Delegate to a standardized component installation sequence to achieve screen_ready by installing required components in dependency order.

## When to Use
When screen_ready requires installing runtime, glyph, font, text, and screen in sequence.

## Inputs / Expected Context
- Target output: screen_ready
- Component sequence: runtime → glyph → font → text → screen
- Available outputs from the current image

## Workflow
[reuse skill: sequential-component-installation | when: screen_ready | provides: runtime, glyph, font, text, screen]

## Verification
- All components in the sequence must be installed in the specified order
- The final component (screen) must be ready
- The required output (screen_ready) must be present in available_outputs

## Constraints / Guardrails
- Missing any component in the sequence voids the image
- Components must be installed in the exact order specified
- Install only missing components needed for the required output
- Submit only when all required outputs are ready

## Output
A successfully installed sequence of components that meets the required output dependencies
