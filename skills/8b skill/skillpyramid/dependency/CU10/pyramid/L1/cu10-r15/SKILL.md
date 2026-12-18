---
name: dependency-cu10-cu10-r15
description: |
  Skill: Sequential Component Installation for Target Output with Runtime Reuse
---

# Skill: Sequential Component Installation for Target Output with Runtime Reuse  
## Purpose
Installs components in a sequence that prioritizes runtime readiness before producing the target output (`raster_ready`).

## When to Use
Use this skill when installing components that require `runtime_ready` as a prerequisite and need `raster_ready` as the final output.

## Inputs / Expected Context
- Starting image with available outputs from `starting_stock`.
- No pre-installed `raster_ready` or `runtime_ready` in starting_stock.

## Workflow
1. [reuse skill: install-runtime | when: runtime_ready required | provides: runtime_ready]  
2. Install `font_ready` using `install_font` if not already available.  
3. Install `glyph_ready` using `install_glyph` if not already available.  
4. Install `raster` component via `install_raster` to produce `raster_ready` as the final step.  
5. Verify `raster_ready` is explicitly produced and no prerequisites are missing.  

## Verification
Confirm `runtime_ready` appears in `available_outputs` from the reused skill and `raster_ready` is confirmed as the final output.  

## Constraints / Guardrails
- Single-use: Installing components with missing prerequisites voids the image.  
- No work units consumed during installation of `runtime_ready` via reuse.  
- `raster_ready` must be installed last to maintain workflow validity.  
- Cannot install `raster` if `runtime_ready` is not available in `available_outputs`.
