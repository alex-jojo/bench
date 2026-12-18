---
name: dependency-cu03-cu03-r14
description: |
  Installs print_ready using shared component installation validation
---

# Print Installation Dependency Chain

## Purpose  
Installs `print_ready` by validating prerequisites through a shared validation skill, ensuring dependencies like `glyph_ready`, `font_ready`, and `raster_ready` are met before installation.

## When to Use  
Use this skill when installing `print_ready` where `glyph_ready`, `font_ready`, and `raster_ready` are available. It relies on shared validation to avoid irreversible failures from missing dependencies.

## Inputs / Expected Context  
- `available_outputs`: Must include `glyph_ready`, `font_ready`, and `raster_ready` for successful validation.  
- `install_tool`: `install_print` for the final `print_ready` output.  

## Workflow  
1. **Validate Prerequisites**: Trigger [reuse skill: component-installation-prerequisite-validation | when: install_glyph, install_font, install_raster | provides: prerequisite validation] to confirm `glyph_ready`, `font_ready`, and `raster_ready` exist in `available_outputs`.  
2. **Install Print**: Execute `install_print` to produce `print_ready` only if all prerequisites are validated.  
3. **Failure Handling**: If validation fails, the image is voided and the order ends. Restart to address missing dependencies.  

## Verification  
- Confirm `print_ready` appears in `available_outputs` after successful installation.  
- Ensure no prerequisite violations occurred during validation or installation.  

## Constraints / Guardrails  
- **Single-Use Rule**: Missing prerequisites void the image irreversibly.  
- **Dependency Scope**: Only `glyph_ready`, `font_ready`, and `raster_ready` are validated; unrelated components like `install_pdf` are ignored.  

## Output  
- `print_ready` produced by `install_print`.  
- A valid `available_outputs` list with no missing_processing_prerequisite errors.
