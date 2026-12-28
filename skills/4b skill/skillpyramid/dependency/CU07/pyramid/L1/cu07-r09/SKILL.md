---
name: dependency-cu07-cu07-r09
description: |
  **Provisional Skill:** Installs components in sequence to achieve pdf_ready by reusing the sequential-component-installation pattern.
---

# Sequential PDF Installation

## Purpose
A reusable pattern for installing components in a predefined order to achieve pdf_ready using the sequential-component-installation skill.

## When to Use
When a work order requires installing components in a specific sequence to achieve pdf_ready.

## Inputs / Expected Context
- Starting_stock with pre-supplied components
- Available_outputs list
- Required_output: pdf_ready

## Workflow
[reuse skill: sequential-component-installation | when: pdf_ready | provides: sequential installation of components]
Submit_installation after all components are ready

## Verification
Check that pdf_ready is achieved and all components (runtime, glyph, font, text, layout, raster, pdf) are installed in order.

## Constraints / Guardrails
- Must install components in exact sequence
- Installing a component before its prerequisite voids the image
- Submit only when all required outputs are ready

## Output
Components installed in sequence to achieve pdf_ready
