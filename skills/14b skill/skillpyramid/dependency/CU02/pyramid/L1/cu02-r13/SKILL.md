---
name: dependency-cu02-cu02-r13
description: |
  Print Installation Prerequisites with Runtime Reuse
---

# Print Installation Prerequisites with Runtime Reuse

## Purpose
Install Print component after ensuring foundational Runtime is available and required dependencies (Glyph, Raster) are installed.

## When to Use
When preparing to install Print component, after verifying Runtime is already installed and Glyph/Raster components are available.

## Inputs / Expected Context
- `runtime_ready` must be available (via prior installation)
- `glyph_ready` and `raster_ready` must be available

## Workflow
1. [reuse skill: runtime-installation-prerequisite | when: foundational prerequisite | provides: runtime_ready]
2. Install `glyph_ready` using install_glyph
3. Install `raster_ready` using install_raster
4. Execute `install_print` to produce `print_ready`

## Verification
- Confirm `runtime_ready`, `glyph_ready`, and `raster_ready` are available before proceeding
- Verify `print_ready` is available after installation

## Constraints / Guardrails
- Runtime must be installed before any dependent components
- Reinstalling Runtime after it is already ready will void the image
- Print installation requires both Glyph and Raster to be ready

## Output
- `print_ready` (Print component successfully installed)
