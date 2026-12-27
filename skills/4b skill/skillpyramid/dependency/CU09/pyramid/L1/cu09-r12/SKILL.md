---
name: dependency-cu09-cu09-r12
description: |
  **Provisional Skill:**
---

This skill ensures `preview_ready` is achieved by leveraging a standardized sequential component installation process to meet its dependencies.

# Provisional Skill

## Purpose
Ensure `preview_ready` is achieved by following a standardized sequential component installation process that satisfies all required dependencies.

## When to Use
When `preview_ready` requires a specific sequence of component installations to be completed in order, particularly when `layout_ready` is a prerequisite.

## Inputs / Expected Context
- The target output `preview_ready`
- The list of components required in sequence: runtime, glyph, font, layout, pdf, raster
- Available outputs from the current image

## Workflow
1. [reuse skill: sequential-component-installation | when: preview_ready | provides: install_sequence]
2. Verify all components in the sequence are installed in the correct order
3. Confirm `preview_ready` is present in available_outputs
4. Submit the work order when all required outputs are achieved

## Verification
- All components in the sequence (runtime → glyph → font → layout → pdf → raster) must be installed in order
- `preview_ready` must be present in available_outputs
- The final component in the sequence (raster) must be ready

## Constraints / Guardrails
- Missing any component in the sequence voids the image
- Components must be installed in the exact order specified
- Install only missing components needed for the required output
- Submit only when all required outputs are ready

## Output
A successfully installed sequence of components that ensures `preview_ready` is achieved through proper dependency fulfillment
