---
name: dependency-cu01-cu01-r17
description: |
  **Provisional Skill:**
---

The trajectory establishes that installing components in the specified sequence achieves required outputs with minimal calls. This skill delegates to a shared installation sequence for foundational components.

# Component Installation Sequence for Screen Output

## Purpose
Delegate installation of prerequisite components in a verified sequence to achieve screen_ready with minimal calls.

## When to Use
When installing components that require a specific sequence of prerequisite installations to produce screen_ready.

## Inputs / Expected Context
- Available outputs from starting_stock
- Work units available for installation
- Required output to achieve (e.g., screen_ready)

## Workflow
[reuse skill: installation-sequence-core | when: installing components in sequence | provides: installation sequence of runtime, glyph, font, text, layout, pdf]  
Submit installation when all required outputs are ready.

## Verification
- All components in the sequence must be installed in order
- screen_ready must be present in available_outputs
- No missing prerequisites during installation

## Constraints / Guardrails
- Components must be installed in the specified sequence
- Installing a component already ready or with missing prerequisites voids the image
- Submit only when all requested outputs are ready
- Single-use installation: reinstalling a component voids the image

## Output
Installation sequence that enables screen_ready through prerequisite component installation
