---
name: dependency-cu07-cu07-r11
description: |
  Achieves preview_ready by installing prerequisite components in sequence, leveraging a standardized installation workflow
---

# Dependency-CU07-CU07-R11

## Purpose
A skill that achieves preview_ready by installing prerequisite components in sequence, leveraging a standardized installation workflow

## When to Use
When preview_ready is the target output and the system requires prior installations of runtime, glyph, font, text, layout, and screen components

## Inputs / Expected Context
- Starting_stock with pre-supplied components
- Available_outputs list
- Required_output: preview_ready

## Workflow
1. [reuse skill: sequential-component-installation | when: required_output is preview_ready | provides: installation sequence up to pdf]
2. Install screen
3. Install preview
4. Submit_installation after all components are ready

## Verification
Check that all components (runtime, glyph, font, text, layout, screen, preview) are installed in order and preview_ready is achieved

## Constraints / Guardrails
- Must follow the sequence of component installations
- Installing a component before its prerequisite voids the image
- Submit only when all required outputs are ready

## Output
Components installed in sequence to achieve preview_ready
