---
name: dependency-cu09-cu09-r04
description: |
  **Provisional Skill:**
---

A skill that delegates sequential component installation to a reusable atomic capability to achieve the required output of `font_ready`, ensuring dependencies are met in the correct order.

# Provisional Skill

## Purpose
Delegate sequential component installation to a reusable atomic capability to achieve the required output of `font_ready`, ensuring dependencies are met in the correct order.

## When to Use
When a work order requires installing components in a specific dependency chain to achieve the required output of `font_ready`.

## Inputs / Expected Context
- The target output `font_ready`
- The list of components required to be installed in order (e.g., `runtime`, `glyph`, `font`)
- Available outputs from the current image

## Workflow
1. [reuse skill: sequential-component-installation | when: target output is `font_ready` | provides: sequential installation to meet dependencies]
2. Verify that `font_ready` is ready
3. Submit the work order when `font_ready` is present in available_outputs

## Verification
- `font_ready` must be installed in the correct sequence (runtime → glyph → font)
- The final component in the sequence (`font`) must be ready
- The required output (`font_ready`) must be present in available_outputs

## Constraints / Guardrails
- Missing any component in the sequence voids the image
- Components must be installed in the exact order specified
- Install only missing components needed for the required output (`font_ready`)
- Submit only when all required outputs are ready

## Output
A successfully installed sequence of components that meets the required output dependencies for `font_ready`
