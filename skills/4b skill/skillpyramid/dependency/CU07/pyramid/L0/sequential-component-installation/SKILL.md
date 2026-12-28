---
name: sequential-component-installation
description: |
  Installs components in a fixed order to achieve required outputs
---

# Sequential Component Installation

## Purpose
A reusable pattern for installing components in a specific sequence to satisfy required outputs.

## When to Use
When a work order requires installing components in a predefined order to achieve a required output.

## Inputs / Expected Context
- Starting_stock with pre-supplied components
- Available_outputs list
- Required_output to achieve

## Workflow
1. [reuse skill: sequential-component-installation | when: installing components in sequence | provides: component installation sequence]
2. Install runtime
3. Install glyph
4. Install font
5. Install text
6. Install layout
7. Install raster
8. Install pdf
9. Submit_installation after all components are ready

## Verification
Check that all components (runtime, glyph, font, text, layout, raster, pdf) are installed in order and required_output is achieved.

## Constraints / Guardrails
- Must install components in exact sequence
- Installing a component before its prerequisite voids the image
- Submit only when all required outputs are ready

## Output
Components installed in sequence to achieve required_output
