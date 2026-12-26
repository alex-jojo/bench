---
name: dependency-cu01-cu01-r05
description: |
  **Provisional Skill:** Delegates component installation sequence to shared workflow for required outputs
---

# Provisional Skill: Component Installation Sequence

## Purpose
Use shared installation sequence to achieve required outputs through dependency chains

## When to Use
When installing components that require a specific sequence of prerequisite installations to produce required outputs

## Inputs / Expected Context
- Available outputs from starting_stock
- Work units available for installation
- Required output to achieve (e.g., glyph_ready, font_ready, layout_ready)

## Workflow
[reuse skill: installation-sequence-core | when: required_output | provides: installation sequence]

## Verification
- All components in the sequence must be installed in order
- Required output must be present in available_outputs
- No missing prerequisites during installation

## Constraints / Guardrails
- Components must be installed in the specified sequence
- Installing a component already ready or with missing prerequisites voids the image
- Submit only when all requested outputs are ready
- Single-use installation: reinstalling a component voids the image

## Output
Installation sequence that enables required outputs through prerequisite component installation
