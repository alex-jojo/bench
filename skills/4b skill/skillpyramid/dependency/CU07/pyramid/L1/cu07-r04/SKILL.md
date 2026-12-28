---
name: dependency-cu07-cu07-r04
description: |
  **Provisional Skill:**
---

Installs components in a predefined sequence to achieve required outputs, delegating to a reusable pattern for sequential installation.

# Provisional Skill

## Purpose
A reusable pattern for installing components in a specific sequence to satisfy required outputs, leveraging a shared installation workflow.

## When to Use
When a work order requires installing components in a predefined order to achieve a required output, particularly when the required output depends on a sequence of prerequisite installations.

## Inputs / Expected Context
- Starting_stock with pre-supplied components
- Available_outputs list
- Required_output to achieve
- Reuse reference to sequential-component-installation skill

## Workflow
1. [reuse skill: sequential-component-installation | when: required_output is font_ready | provides: sequential installation of runtime → glyph → font → text → layout → raster → pdf]
2. Submit_installation after all components are ready

## Verification
Check that all components (runtime, glyph, font, text, layout, raster, pdf) are installed in order and required_output is achieved.

## Constraints / Guardrails
- Must install components in exact sequence
- Installing a component before its prerequisite voids the image
- Submit only when all required outputs are ready

## Output
Components installed in sequence to achieve required_output
