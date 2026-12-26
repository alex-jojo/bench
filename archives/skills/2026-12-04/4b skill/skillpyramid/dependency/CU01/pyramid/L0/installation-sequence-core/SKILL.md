---
name: installation-sequence-core
description: |
  Reusable atomic skill for standardized prerequisite component installation sequences
---

# Component Installation Sequence

## Purpose
Establish a standardized installation order for prerequisite components to ensure required outputs are achieved through dependency chains.

## When to Use
When installing components that require a specific sequence of prerequisite installations to produce required outputs.

## Inputs / Expected Context
- Available outputs from starting_stock
- Work units available for installation
- Required output to achieve (e.g., export_ready, font_ready, layout_ready)

## Workflow
1. [reuse skill: installation-sequence-core | when: runtime_required | provides: runtime_ready]
2. [reuse skill: installation-sequence-core | when: glyph_required | provides: glyph_ready]
3. [reuse skill: installation-sequence-core | when: font_required | provides: font_ready]
4. [reuse skill: installation-sequence-core | when: text_required | provides: text_ready]
5. [reuse skill: installation-sequence-core | when: layout_required | provides: layout_ready]
6. [reuse skill: installation-sequence-core | when: pdf_required | provides: pdf_ready]
7. Submit installation when all required outputs are ready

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
