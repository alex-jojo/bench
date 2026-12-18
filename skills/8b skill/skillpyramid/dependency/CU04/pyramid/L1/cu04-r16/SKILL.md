---
name: dependency-cu04-cu04-r16
description: |
  Skill: Raster Installation Dependency Verification with Shared Prerequisites
---

### Skill: Raster Installation Dependency Verification with Shared Prerequisites  
**Supported Rules**:  
1. **Prerequisite Dependency**: Installing `raster_ready` requires prior installation of specific components, including `font_ready`, which depends on `runtime_ready` and `glyph_ready` via shared atomic operations.  
2. **Single-Use Constraint**: Installing a component that is already ready or lacks prerequisites voids the image, ending the order.  
3. **Order of Operations**: Components like `font_ready` (dependent on `runtime_ready` and `glyph_ready`) must be installed before `raster_ready`.  

**Unresolved Cases**:  
- The exact prerequisites for `raster_ready` remain untested, but `font_ready` is implied as a critical dependency.  
- The role of `runtime_ready` (already present in starting_stock) in enabling `raster_ready` is unverified.  

**Applicability**: This skill applies to work orders requiring `raster_ready`, emphasizing the need to verify prerequisites (e.g., `font`, `glyph`, or `layout` components) before attempting installation.  

**Alternative Explanations**:  
- The failure in `CU04-R16` could stem from a missing component not listed in the trajectory (e.g., `preview_ready` or `print_ready`).  
- The presence of `runtime_ready` might implicitly satisfy a prerequisite, but this is not confirmed by the evidence.  

**Caveat**: A single failure does not establish an absolute rule. Prerequisite dependencies must be validated per instance.  

### Workflow  
1. [reuse skill: install-runtime-glyph | when: font_ready installation | provides: runtime and glyph prerequisites]  
2. Confirm `runtime_ready` and `glyph_ready` are present in available_outputs.  
3. Install `font_ready` using install_font tool.  
4. Verify `font_ready` is available before attempting `raster_ready` installation.  

### Constraints / Guardrails  
- Must install `runtime_ready` and `glyph_ready` via shared atomic operation before `font_ready`.  
- Installing `raster_ready` without `font_ready` voids the image.  
- Only install if all prerequisites (including shared atomic operations) are met.
