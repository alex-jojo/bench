---
name: dependency-cu05-cu05-r15
description: |
  Provisional Skill for Raster Installation with Reused Dependency Chain
---

# Provisional Skill for Raster Installation with Reused Dependency Chain  

## Purpose  
Install `raster_ready` by reusing the foundational Runtime → Glyph → Font → Text dependency chain as a prerequisite.  

## When to Use  
When installing `raster_ready` after confirming the base dependency chain is complete.  

## Inputs / Expected Context  
- Starting image with no ready outputs (or reuse `runtime_ready` if available in `starting_stock`).  
- `text_ready` must be available via the reused dependency chain.  

## Workflow  
1. [reuse skill: runtime-glyph-font-text-chain | when: base dependencies required | provides: text_ready]  
2. Install `install_raster` to produce `raster_ready`.  
3. Submit once `raster_ready` is confirmed.  

## Verification  
- Confirm `text_ready` is present in `available_outputs` via the reused skill.  
- Confirm `raster_ready` is present in `available_outputs` without voiding the image.  

## Constraints / Guardrails  
- The dependency chain (Runtime → Glyph → Font → Text) is managed by the reused skill. Do not manually install these components.  
- Reuse `runtime_ready` if already present in `starting_stock` to avoid redundant installations.  
- Do not proceed to install `raster_ready` until the reused chain is fully completed.  

## Output  
`raster_ready`, confirmed after successful dependency chain reuse and installation.
