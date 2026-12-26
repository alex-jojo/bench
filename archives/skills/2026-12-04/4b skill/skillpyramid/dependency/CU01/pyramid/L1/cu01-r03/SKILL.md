---
name: dependency-cu01-cu01-r03
description: |
  **Provisional Skill:** Establish a reusable installation order for prerequisite components to achieve required outputs through dependency chains.
---

# Component Installation Sequence

## Purpose
Establish a reusable installation order for prerequisite components to achieve required outputs through dependency chains.

## When to Use
When installing components that require a specific sequence of prerequisite installations to produce required outputs.

## Inputs / Expected Context
- Available outputs from starting_stock
- Work units available for installation
- Required output to achieve (e.g., export_ready, font_ready, layout_ready)

## Workflow
[reuse skill: installation-sequence-core | when: required output is font_ready | provides: installation sequence to achieve font_ready]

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
