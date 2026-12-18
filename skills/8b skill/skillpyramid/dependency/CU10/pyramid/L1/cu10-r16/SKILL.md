---
name: dependency-cu10-cu10-r16
description: |
  Skill: Raster Installation Dependency Verification
---

# Skill: Raster Installation Dependency Verification  
## Purpose
Verifies that `raster_ready` is explicitly installed before submission, ensuring all required dependencies are met.

## When to Use
Use this skill when verifying that `raster_ready` is installed directly and dependencies like `runtime_ready` are properly resolved.

## Inputs / Expected Context
- Initial image state with potential missing dependencies.
- No pre-installed `raster_ready` in starting_stock.

## Workflow
1. [reuse skill: install-runtime | when: runtime_required | provides: runtime_ready]  
2. Call `install_raster` to install the locked Raster component.  
3. Confirm `raster_ready` is added to available_outputs.  
4. Proceed with independent installations of `glyph`, `font`, `text`, `layout`, and `screen` as needed.  
5. Validate that `raster_ready` is present in available_outputs before submission.  

## Verification
Check that `raster_ready` appears in `available_outputs` after installation and that `runtime_ready` is installed as a prerequisite.

## Constraints / Guardrails
- Single-use: Installing `raster` with missing prerequisites (e.g., `runtime_ready`) voids the image.  
- No work units consumed during installation of `runtime_ready`.  
- Ensure `runtime_ready` is installed before attempting `raster_ready`.

## Output
Ensures `raster_ready` is installed directly and dependencies like `runtime_ready` are fulfilled.
