---
name: dependency-cu07-cu07-r08
description: |
  **Provisional Skill:**
---

A skill that ensures components are installed in a predefined sequence to achieve the required output (layout_ready), avoiding unnecessary installations that violate prerequisite rules.

# Sequential Component Installation (Revised)

## Purpose
A reusable pattern for installing components in a specific sequence to achieve a required output, ensuring only necessary components are installed.

## When to Use
When a work order requires installing components in a predefined order to achieve a required output, and the sequence must adhere to prerequisite rules.

## Inputs / Expected Context
- Starting_stock with pre-supplied components
- Available_outputs list
- Required_output to achieve (specifically layout_ready)

## Workflow
1. [reuse skill: sequential-component-installation | when: required_output is layout_ready | provides: sequential installation up to layout_ready]
2. Submit_installation after all components are ready

## Verification
Check that components (runtime, glyph, font, text, layout) are installed in order and `layout_ready` is achieved. Ensure no unnecessary components (e.g., export, screen) are installed after layout_ready.

## Constraints / Guardrails
- Must install components in exact sequence up to required_output
- Installing a component before its prerequisite voids the image
- Submit only when all required outputs are ready
- Do not install components beyond the required_output

## Output
Components installed in sequence to achieve required_output (layout_ready) to avoid voiding the image
