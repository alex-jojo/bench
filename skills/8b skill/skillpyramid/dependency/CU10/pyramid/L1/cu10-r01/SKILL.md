---
name: dependency-cu10-cu10-r01
description: |
  Sequential Component Installation for Export Readiness with Runtime Reuse
---

# Sequential Component Installation for Export Readiness with Runtime Reuse

## Purpose
Installs components in an ordered sequence to achieve export readiness, reusing the runtime installation skill as a prerequisite.

## When to Use
Use this skill when installing components that require runtime readiness as a foundational prerequisite, followed by glyph, font, text, and other dependent components in sequence.

## Inputs / Expected Context
- Initial image state with starting_stock components.
- No pre-installed `runtime_ready`; requires explicit installation via reuse.

## Workflow
[reuse skill: install-runtime | when: runtime is needed | provides: runtime_ready]  
1. Call `install_glyph` to install the locked Glyph component.  
2. Call `install_font` to install the locked Font component.  
3. Call `install_text` to install the locked Text component.  
4. Call `install_raster` to install the locked Raster component.  
5. Call `install_pdf` to install the locked PDF component.  
6. Call `install_export` to install the locked Export component.  
7. Submit the work image for `export_ready` when all prerequisites are met.  

## Verification
Check that `export_ready` appears in `available_outputs` after installation. Confirm `runtime_ready` is available before proceeding with dependent components.

## Constraints / Guardrails
- Single-use: Installing components with missing prerequisites voids the image.  
- Work units consumed during installation.  
- `runtime_ready` must be available before proceeding with `glyph_ready` or other dependent components.  

## Output
Provides `export_ready` as the final output, with `runtime_ready` handled via reuse.
