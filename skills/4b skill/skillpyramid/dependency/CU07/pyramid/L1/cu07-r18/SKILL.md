---
name: dependency-cu07-cu07-r18
description: |
  **Provisional Skill:** Installs components in a predefined sequence to achieve required outputs, with a fallback to shared installation pattern
---

# Sequential Component Installation with Fallback

## Purpose
A reusable pattern for installing components in a specific sequence to satisfy required outputs, particularly when a specific component (e.g., screen) fails due to unobserved dependencies.

## When to Use
When a work order requires installing components in a predefined order to achieve a required output, particularly when a specific component (e.g., screen) fails due to unobserved dependencies.

## Inputs / Expected Context
- Starting_stock with pre-supplied components
- Available_outputs list
- Required_output to achieve
- [reuse skill: sequential-component-installation | when: required_output is screen_ready | provides: sequential installation of runtime → glyph → font → text → layout → raster → pdf]

## Workflow
1. [reuse skill: sequential-component-installation | when: required_output is screen_ready | provides: sequential installation of runtime → glyph → font → text → layout → raster → pdf]
2. If screen_ready is not achieved, attempt to install screen with additional checks for unobserved dependencies
3. Submit_installation after all components are ready

## Verification
Check that components (runtime, glyph, font, text, layout, raster, pdf) are installed in order and required_output is achieved. If screen_ready is not achieved, verify for unobserved dependencies.

## Constraints / Guardrails
- Must install components in exact sequence
- Installing a component before its prerequisite voids the image
- Submit only when all required outputs are ready
- Fallback to shared installation pattern when specific component (e.g., screen) fails

## Output
Components installed in sequence to achieve required_output, with fallback to shared installation pattern when specific components fail
