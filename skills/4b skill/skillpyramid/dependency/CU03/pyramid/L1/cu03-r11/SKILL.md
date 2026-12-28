---
name: dependency-cu03-cu03-r11
description: |
  **Provisional Skill:** Manages installation of components in sequence to achieve preview_ready through prerequisite validation.
---

# Provisional Skill: Installation Sequence for Preview Ready

## Purpose
Uses a validated installation sequence to achieve preview_ready by delegating prerequisite validation and sequencing to the shared installation-sequence-with-prereq-validation skill.

## When to Use
When preview_ready is required and components must be installed in the sequence: runtime, glyph, font, raster, screen, preview.

## Inputs / Expected Context
- Required output: preview_ready
- Component sequence: runtime, glyph, font, raster, screen, preview
- Available outputs from the work image

## Workflow
1. [reuse skill: installation-sequence-with-prereq-validation | when: preview_ready required | provides: installation sequence validation]
2. [reuse skill: installation-sequence-with-prereq-validation | when: preview_ready required | provides: installation sequence validation]
3. Submit the work order once preview_ready is confirmed.

## Verification
- Check that available_outputs includes all installed components in the correct sequence.
- Confirm preview_ready is present and no irreversible failures occurred during installation.

## Constraints / Guardrails
- Components must be installed in the exact sequence: runtime → glyph → font → raster → screen → preview.
- Prerequisites must be installed before proceeding to the next step.
- Missing prerequisites void the installation and end the order.

## Output
preview_ready is achieved through a validated installation sequence, ensuring all prerequisites are met before finalizing the required output.
