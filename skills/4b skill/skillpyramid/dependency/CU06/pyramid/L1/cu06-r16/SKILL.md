---
name: dependency-cu06-cu06-r16
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The required output `raster_ready` must be explicitly installed via the `install_raster` tool after completing the prerequisite installation sequence. Observations confirm that the task failed because the required output was not achieved, despite installing other components (e.g., `install_print`). The failure was attributed to a missing prerequisite for `install_print`, but this does not establish a dependency chain between other components and `raster_ready`.  

**Observed Conditions:**  
- The starting stock includes `runtime_ready`.  
- The trajectory attempted to install non-target components (`glyph`, `font`, `text`, `layout`, `screen`, `print`) but never `raster`.  
- The final failure was due to a prerequisite error in `install_print`, not the lack of `raster_ready`.  

**Untested Possibility vs. Ruled-Out Case:**  
- **Untested:** Could `install_print` or other components indirectly enable `raster_ready`? The evidence does not confirm or deny this.  
- **Ruled-Out:** Installing non-target components (e.g., `install_print`) does not guarantee `raster_ready` is achieved. The required output must be directly installed.  

**Rule:**  
Install `raster_ready` directly via `install_raster` after completing the prerequisite installation sequence defined in `prerequisite-installation-sequence`. Do not rely on indirect dependencies or unrelated component installations.

# Prerequisite Installation Sequence for Raster

## Purpose
A reusable atomic skill defining the mandatory installation order of components (runtime, glyph, font, text, layout, pdf) required to validate the installation of `raster_ready`.

## When to Use
When installing `raster_ready` or any component dependent on the prerequisite sequence.

## Inputs / Expected Context
- No direct inputs; relies on system state and installation tools.
- Starting stock includes `runtime_ready` (as per common instructions).

## Workflow
1. [reuse skill: prerequisite-installation-sequence | when: initial setup | provides: sequence_complete]
2. [reuse skill: install_raster | when: after sequence | provides: raster_ready]

## Verification
- Confirm all six components (runtime_ready, glyph_ready, font_ready, text_ready, layout_ready, pdf_ready) are installed in sequence.
- Validate that `raster_ready` is installed successfully after the sequence.

## Constraints / Guardrails
- Must be executed in strict order; skipping any step voids the image.
- Single-use installations; reinstallation of already ready components is invalid.
- Cannot be used independently of the components it prepares for (`raster_ready`).

## Output
A validated sequence of installations enabling the installation of `raster_ready`.
