---
name: dependency-cu09-cu09-r09
description: |
  **Provisional Skill:**
---

To achieve the required output `pdf_ready`, delegate component installation to a reusable sequence skill.

# Provisional Skill

## Purpose
Delegate component installation to a standardized sequence skill to ensure prerequisite components are installed in the correct order for `pdf_ready`.

## When to Use
When a work order requires installing components in a specific dependency chain to achieve `pdf_ready`.

## Inputs / Expected Context
- A target output of `pdf_ready`
- The list of components: `runtime`, `glyph`, `font`, `layout`, `pdf`
- Available outputs from the current image

## Workflow
[reuse skill: sequential-component-installation | when: target output is pdf_ready | provides: installation sequence for runtime → glyph → font → layout → pdf]  
Submit the work order when `pdf_ready` is confirmed in `available_outputs`.

## Verification
- `pdf_ready` must be present in `available_outputs`
- All components in the sequence must be installed in the specified order
- The required output must be validated through submission

## Constraints / Guardrails
- Missing any component in the sequence voids the image
- Components must be installed in the exact order specified
- Install only missing components needed for the required output
- Submit only when all required outputs are ready

## Output
A successfully installed sequence of components that meets the required output dependencies for `pdf_ready`
