---
name: dependency-cu01-cu01-r18
description: |
  **Provisional Skill:** Track installation failure of `screen` component when prerequisite dependencies are unmet, leveraging a shared installation sequence for foundational components.
---

# Component Installation Trajectory

## Purpose
Track the installation failure of `screen` component when prerequisite dependencies are unmet, while leveraging a shared installation sequence for foundational components.

## When to Use
When attempting to install `screen` after installing `glyph_ready` and `raster_ready`, but before completing the shared installation sequence for prerequisite components.

## Inputs / Expected Context
- Available outputs from starting_stock
- Work units available for installation
- Required output to achieve (e.g., `screen_ready`)
- Existing installed components (`glyph_ready`, `raster_ready`)

## Workflow
1. [reuse skill: installation-sequence-core | when: installing screen prerequisites | provides: runtime → glyph → font → text → layout → pdf installation sequence]
2. Install `screen` component
3. Verify `screen_ready` in available_outputs
4. If `screen_ready` is not present, identify missing prerequisite from shared sequence

## Verification
- `screen_ready` must be present in available_outputs after installation
- Shared sequence components (runtime, glyph, font, text, layout, pdf) must be installed in order
- Missing prerequisite must be identified through failed installation

## Constraints / Guardrails
- Shared sequence must be completed before attempting to install `screen`
- Installing `screen` without completed sequence voids the image
- Single-use installation: reinstalling components voids the image
- Prerequisite identification must follow the shared sequence's logical dependencies

## Output
Installation failure diagnosis for `screen` component when prerequisite dependencies are unmet, with reference to the shared installation sequence for foundational components
