---
name: dependency-cu09-cu09-r15
description: |
  **Provisional Skill:**
---

The required output `raster_ready` is achieved by delegating to a standardized component installation sequence.

# Provisional Skill

## Purpose
Delegate component installation sequence to a reusable atomic capability to ensure required output dependencies are met.

## When to Use
When `raster_ready` requires installing components in the order: runtime → glyph → font → layout → pdf → raster.

## Inputs / Expected Context
- Target output: `raster_ready`
- Component sequence: [runtime, glyph, font, layout, pdf, raster]
- Available outputs from the current image

## Workflow
[reuse skill: sequential-component-installation | when: target output is raster_ready and components are runtime, glyph, font, layout, pdf, raster | provides: raster_ready through sequential installation]

## Verification
- All components in the sequence must be installed in the specified order
- The final component in the sequence must be ready
- The required output `raster_ready` must be present in available_outputs

## Constraints / Guardrails
- Missing any component in the sequence voids the image
- Components must be installed in the exact order specified
- Install only missing components needed for the required output
- Submit only when all required outputs are ready

## Output
A successfully installed sequence of components that meets the required output dependencies
