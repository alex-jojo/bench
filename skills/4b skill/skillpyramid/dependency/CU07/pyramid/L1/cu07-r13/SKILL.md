---
name: dependency-cu07-cu07-r13
description: |
  **Provisional Skill:** Installs components in a sequence to achieve print_ready by leveraging standardized installation workflows.
---

# Provisional Skill: Print Installation

## Purpose
A reusable pattern for installing components in a sequence to achieve print_ready by leveraging standardized installation workflows.

## When to Use
When a work order requires installing components in a predefined sequence to achieve print_ready, with the sequence derived from a shared installation pattern.

## Inputs / Expected Context
- Starting_stock with pre-supplied components
- Available_outputs list
- Required_output: print_ready
- Existing installation sequence from shared pattern

## Workflow
1. [reuse skill: sequential-component-installation | when: required_output is print_ready | provides: sequence of runtime → glyph → font → text → layout → raster → pdf]
2. Install print
3. Submit_installation after all components are ready

## Verification
Check that all components (runtime, glyph, font, text, layout, raster, pdf, print) are installed in order and print_ready is achieved.

## Constraints / Guardrails
- Must follow the sequence from the shared pattern
- Installing a component before its prerequisite voids the image
- Submit only when all required outputs (print_ready) are ready

## Output
Components installed in sequence to achieve print_ready
