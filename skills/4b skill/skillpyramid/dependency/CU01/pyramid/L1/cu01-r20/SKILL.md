---
name: dependency-cu01-cu01-r20
description: |
  **Provisional Skill:** Uses a shared installation sequence to achieve text_ready by installing prerequisite components in the correct order.
---

# Component Installation Sequence for Text Output

## Purpose
Use a shared installation sequence to achieve text_ready by installing prerequisite components in the correct order.

## When to Use
When text_ready is the required output and prerequisite components (runtime, glyph, font, text) must be installed in sequence.

## Inputs / Expected Context
- Available outputs from starting_stock
- Work units available for installation
- Required output: text_ready

## Workflow
[reuse skill: installation-sequence-core | when: required_output is text_ready | provides: installation sequence of runtime, glyph, font, text, layout, pdf]

## Verification
- All components in the sequence must be installed in order
- text_ready must be present in available_outputs
- No missing prerequisites during installation

## Constraints / Guardrails
- Components must be installed in the specified sequence
- Installing a component already ready or with missing prerequisites voids the image
- Submit only when text_ready is ready
- Single-use installation: reinstalling a component voids the image

## Output
Installation sequence that enables text_ready through prerequisite component installation
