---
name: dependency-cu05-cu05-r11
description: |
  Provisional Skill: Preview Dependency Chain with Reused Base
---

### Provisional Skill: Preview Dependency Chain with Reused Base

**Observed Rule:**  
To achieve `preview_ready`, the trajectory requires reusing the foundational `runtime-glyph-font-text` chain, then sequentially installing `raster_ready`, `screen_ready`, and finally `preview_ready`. This preserves the dependency chain while abstracting the shared base installation.

**Applicability:**  
The evidence confirms that installing `preview` without the base chain would void the image. By reusing the shared skill, we ensure prerequisites are met without redundant steps. The observed workflow aligns with the instruction to "install only the missing components needed for required_output."

**Unresolved Cases:**  
- **Untested Possibility:** Could `preview` depend on a subset of these components (e.g., skipping `raster` or `screen`)? The trajectory does not test minimal dependencies.  
- **Alternative Explanations:** The order of installation might be coincidental (e.g., `runtime` is a universal prerequisite for all components). The absence of explicit dependency definitions in the tool descriptions leaves room for other interpretations.  

## Purpose
Provide the extended dependency chain needed for `preview_ready` by reusing the foundational runtime-glyph-font-text sequence and adding raster, screen, and preview components.

## When to Use
When setting up the full dependency chain for `preview_ready`, after ensuring the base runtime-glyph-font-text-chain is already installed or will be installed via reuse.

## Inputs / Expected Context
- Starting image with no ready outputs (or reuse `text_ready` if available in `starting_stock` from the shared chain).
- No prior installations of `raster_ready`, `screen_ready`, or `preview_ready`.

## Workflow
1. [reuse skill: runtime-glyph-font-text-chain | when: setting up base dependencies for higher-level components | provides: text_ready]
2. Install `install_raster` to produce `raster_ready`.
3. Install `install_screen` to produce `screen_ready`.
4. Install `install_preview` to produce `preview_ready`.
5. Submit once `preview_ready` is confirmed.

## Verification
- Confirm `text_ready` is present (via reuse) and `preview_ready` is achieved without voiding the image.
- Ensure `raster_ready` and `screen_ready` are installed in sequence after the base chain.
- Validate no intermediate steps failed due to missing prerequisites.

## Constraints / Guardrails
- Must reuse the `runtime-glyph-font-text-chain` skill before proceeding to raster, screen, or preview.
- Reuse `text_ready` if already present in `starting_stock` to avoid redundant installations.
- Do not proceed to install `preview` until the base chain and raster/screen components are fully completed.

## Output
`preview_ready`, achieved through the combined sequence of reused base dependencies and subsequent raster, screen, and preview installations.
