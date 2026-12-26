---
name: dependency-cu01-cu01-r02
description: |
  **Provisional Skill:**
---

Establish a reusable installation order for prerequisite components to ensure required outputs are achieved through dependency chains, with explicit reuse of the installation-sequence-core for core component installation.

# Component Installation Sequence

## Purpose
Establish a reusable installation order for prerequisite components to ensure required outputs are achieved through dependency chains, with explicit reuse of the installation-sequence-core for core component installation.

## When to Use
When installing components that require a specific sequence of prerequisite installations to produce required outputs, particularly for export_ready.

## Inputs / Expected Context
- Available outputs from starting_stock
- Work units available for installation
- Required output to achieve (e.g., export_ready, font_ready, layout_ready)

## Workflow
[reuse skill: installation-sequence-core | when: required output is export_ready | provides: installation sequence of runtime, glyph, font, text, layout, pdf]
Install raster_ready
Submit installation when all required outputs are ready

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
