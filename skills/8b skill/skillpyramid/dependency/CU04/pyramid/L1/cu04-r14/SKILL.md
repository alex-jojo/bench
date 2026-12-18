---
name: dependency-cu04-cu04-r14
description: |
  Provisional Skill: Print Installation Prerequisites with Shared Runtime/Glyph Setup
---

### Provisional Skill: Print Installation Prerequisites with Shared Runtime/Glyph Setup  
**Supported Rules**:  
- **Shared Prerequisite Rule**: Before installing `print_ready`, ensure `runtime_ready` and `glyph_ready` are installed via [reuse skill: install-runtime-glyph | when: font_ready prerequisites | provides: runtime and glyph components].  
- **Dependency Rule**: Installing `print_ready` requires `raster_ready` (untested possibility).  
- **Prerequisite Rule**: Missing components in the workflow (e.g., `raster_ready`) cause irreversible failure during `install_print`.  

**Observations**:  
- The trajectory failed at `install_print` with a `missing_processing_prerequisite` error.  
- Prior steps installed `screen_ready`, `text_ready`, `layout_ready`, and `preview_ready`, but `raster_ready` was not installed.  
- The starting stock included `font_ready`, `glyph_ready`, and `runtime_ready`, but `raster_ready` was absent.  

**Unresolved Cases**:  
- The failure could be due to an untested dependency (e.g., `raster_ready` required for `print_ready`).  
- Alternative explanations include missing dependencies not explicitly listed (e.g., `export_ready`, `pdf_ready`, or other components).  

**Key Distinction**:  
- **Untested Possibility**: `print_ready` requires `raster_ready` (not confirmed by evidence).  
- **Evidence Rules Out**: The failure was not caused by the absence of `font_ready`, `glyph_ready`, or `runtime_ready` (already present in starting stock).  

**Recommendation**: Future workflows must verify all dependencies for `print_ready` (e.g., `raster_ready`) before attempting installation.

### Workflow
1. [reuse skill: install-runtime-glyph | when: font_ready prerequisites | provides: runtime and glyph components]  
2. Install `screen_ready` using install_screen tool.  
3. Install `text_ready` using install_text tool.  
4. Install `layout_ready` using install_layout tool.  
5. Install `preview_ready` using install_preview tool.  
6. Install `print_ready` using install_print tool.  

### Constraints / Guardrails
- Must install `runtime_ready` and `glyph_ready` via the shared skill before proceeding to `print_ready` dependencies.  
- Missing `raster_ready` or other untested dependencies will cause irreversible failure.  
- Only install `print_ready` after confirming all required components are available.
