---
name: dependency-cu01-cu01-r09
description: |
  **Provisional Skill:** Delegates component installation sequence to a reusable core skill to achieve pdf_ready
---

# Component Installation Sequence for PDF Output

## Purpose
Delegate component installation sequence to a reusable core skill to achieve pdf_ready through standardized prerequisite dependencies.

## When to Use
When installing components in a specific sequence to produce pdf_ready, leveraging a shared installation pattern.

## Inputs / Expected Context
- Available outputs from starting_stock
- Work units available for installation
- Target output: pdf_ready

## Workflow
[reuse skill: installation-sequence-core | when: pdf_ready | provides: installation sequence of runtime, glyph, font, text, layout, and pdf components]
Submit installation when all required outputs are ready

## Verification
- Core skill's installation sequence is executed in order
- pdf_ready appears in available_outputs
- No missing prerequisites during installation

## Constraints / Guardrails
- Core skill's sequence must be followed exactly
- Installing a component already ready or with missing prerequisites voids the image
- Submit only when all requested outputs are ready
- Single-use installation: reinstalling a component voids the image

## Output
Execution of installation sequence through reusable core skill, resulting in pdf_ready
