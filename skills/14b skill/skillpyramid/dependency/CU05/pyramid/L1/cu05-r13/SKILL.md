---
name: dependency-cu05-cu05-r13
description: |
  Print Component Installation Sequence with Reused Dependencies
---

# Print Component Installation Sequence with Reused Dependencies  

## Purpose  
Install the Print component (`install_print`) by leveraging the pre-established Runtime → Glyph → Font → Text dependency chain as a foundational prerequisite.  

## When to Use  
When installing the Print component (`print_ready`) after confirming the foundational dependencies (Runtime → Glyph → Font → Text) are already installed via `runtime-glyph-font-text-chain`.  

## Inputs / Expected Context  
- The `runtime-glyph-font-text-chain` skill must be completed (i.e., `text_ready` is available).  
- No prior installation of `raster_ready` or `print_ready`.  

## Workflow  
1. [reuse skill: runtime-glyph-font-text-chain | when: foundational dependencies are unmet | provides: text_ready]  
2. Install `install_raster` to produce `raster_ready`.  
3. Install `install_print` to produce `print_ready`.  
4. Submit once `print_ready` is confirmed.  

## Verification  
- Confirm `print_ready` is present in `available_outputs` without voiding the image.  
- Ensure `raster_ready` was installed after `text_ready` from the shared dependency chain.  

## Constraints / Guardrails  
- Must install Raster (`raster_ready`) after the shared dependency chain and before Print (`print_ready`). Skipping Raster risks irreversible failure.  
- Reuse `runtime-glyph-font-text-chain` if `text_ready` is already present in `starting_stock` to avoid redundant installations.  
- Do not submit until both `raster_ready` and `print_ready` are confirmed.  

## Output  
`print_ready`, achieved by combining the shared dependency chain with Raster and Print installations.
