---
name: dependency-cu10-cu10-r11
description: |
  Install Preview component only after all prerequisite components (Runtime, Glyph, Font, Layout, Screen) are installed to achieve `preview_ready` using the sequential installation pattern.
---

# Install Preview with Sequential Dependencies

## Purpose
Ensure `preview_ready` is achieved by installing components in the correct order with dependency validation.

## When to Use
When `preview_ready` requires prerequisite components (Runtime, Glyph, Font, Layout, Screen) to be installed first.

## Inputs / Expected Context
- Available outputs from the current image
- Target output: `preview_ready`
- Required components: Runtime, Glyph, Font, Layout, Screen
- Work units available for installation

## Workflow
[reuse skill: installation-sequence-pattern | when: installing Preview after prerequisites | provides: installation sequence pattern ensuring prerequisites are met]

## Verification
- All required components (Runtime, Glyph, Font, Layout, Screen) are present in available_outputs
- No installation steps were voided due to missing prerequisites
- `preview_ready` is explicitly present in available_outputs

## Constraints / Guardrails
- Components must be installed in the specified order
- Missing prerequisites void the image and end the order
- Installation of already installed components is invalid
- Submit only when all target outputs are ready

## Output
A work image with all required components installed in the specified sequence, and `preview_ready` achieved
