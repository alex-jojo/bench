---
name: dependency-cu01-cu01-r06
description: |
  **Provisional Skill:**
---

The trajectory demonstrates that installing the `install_preview` tool results in a failure due to a missing prerequisite, even though the required output (`glyph_ready`) was successfully achieved earlier. This skill now delegates to a reusable installation sequence to ensure prerequisite components are installed in order before attempting preview.

# Component Installation with Prerequisite Sequence

## Purpose
Install components in a specified sequence to meet prerequisites before attempting preview installation, preventing missing prerequisite errors.

## When to Use
When installing preview components after ensuring all prerequisite components (runtime, glyph, font, text, layout, pdf) are installed in sequence.

## Inputs / Expected Context
- Available outputs from starting_stock
- Work units available for installation
- Required output to achieve (e.g., preview_ready)

## Workflow
1. [reuse skill: installation-sequence-core | when: installing prerequisite components | provides: runtime → glyph → font → text → layout → pdf sequence]
2. Install preview component
3. Submit installation when all required outputs are ready

## Verification
- All components in the sequence must be installed in order
- Preview component must be installed after sequence completion
- Required output (preview_ready) must be present in available_outputs
- No missing prerequisites during installation

## Constraints / Guardrails
- Components must be installed in the specified sequence
- Installing a component already ready or with missing prerequisites voids the image
- Submit only when all requested outputs are ready
- Single-use installation: reinstalling a component voids the image

## Output
Installation sequence that enables preview_ready through prerequisite component installation
