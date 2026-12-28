---
name: dependency-cu07-cu07-r16
description: |
  **Provisional Skill: Sequential Component Installation Fix**
---

# Provisional Skill: Sequential Component Installation Fix

## Purpose
A work order that failed due to invalid PDF installation but could have succeeded by following a sequential component installation pattern to achieve raster_ready.

## When to Use
When a work order requires installing components in a predefined sequence to achieve a required output, particularly when prior installations failed due to missing prerequisites.

## Inputs / Expected Context
- Starting_stock with pre-supplied components (e.g., runtime_ready)
- Available_outputs list
- Required_output to achieve (e.g., raster_ready)

## Workflow
1. [reuse skill: sequential-component-installation | when: required_output is raster_ready | provides: sequential installation of components]
2. Submit_installation after all components are ready

## Verification
Check that all components (runtime, glyph, font, text, layout, raster, pdf) are installed in order and required_output (raster_ready) is achieved.

## Constraints / Guardrails
- Must follow the exact sequence defined by the shared skill
- Installing a component before its prerequisite voids the image
- Submit only when all required outputs are ready
- Cannot bypass raster_ready installation without valid reason

## Output
Components installed in sequence to achieve required_output (raster_ready)
