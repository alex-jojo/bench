---
name: dependency-cu07-cu07-r16
description: |
  Validates raster installation prerequisites through shared runtime-glyph sequence
---

# Raster Installation Dependency and Prerequisite Validation

## Purpose  
Ensures raster installation prerequisites are met by leveraging the shared runtime-glyph sequence before proceeding with raster component installation.

## When to Use  
Use this skill when installing `raster_ready` requires verifying prerequisite components and ensuring dependency sequences like runtime → glyph are properly executed.

## Inputs / Expected Context  
- `raster_ready` must be explicitly installed as the required output.  
- No other components are required for this atomic sequence.  

## Workflow  
1. [reuse skill: runtime-glyph-installation | when: runtime and glyph prerequisites | provides: runtime_ready, glyph_ready]  
2. Install `install_raster` to produce `raster_ready`.  
3. Validate `raster_ready` is in `available_outputs` before proceeding.  

## Verification  
- Confirm `raster_ready` is present in `available_outputs`.  
- Ensure no irreversible failures occurred during installation.  
- Verify the runtime → glyph sequence completed successfully.  

## Constraints / Guardrails  
- This sequence is critical for tasks requiring `raster_ready` or dependent components like `pdf_ready`.  
- Installing `raster_ready` without prior `runtime_ready` or `glyph_ready` voids the image.  
- Do not omit the runtime-glyph sequence; it is required for prerequisite validation.  

## Output  
Provides `raster_ready` for use in higher-level tasks while ensuring critical dependency sequences are fulfilled.
