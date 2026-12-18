---
name: dependency-cu04-cu04-r02
description: |
  Provisional Skill: Export Installation Dependency with Font Prerequisites
---

### Provisional Skill: Export Installation Dependency with Font Prerequisites  
**Supported Rules**:  
- `install_export` requires `layout_ready` as a prerequisite.  
- Installing `export_ready` without fulfilling its dependencies (e.g., `layout_ready`) results in a `missing_processing_prerequisite` failure.  
- Font_ready installation requires runtime_ready and glyph_ready as prerequisites, which are handled via [reuse skill: install-runtime-glyph | when: font_ready installation required | provides: runtime and glyph prerequisites].  

**Applicability**:  
- This rule applies when `install_export` is attempted in a context where `layout_ready` is not yet installed.  
- The observed failure in the trajectory confirms that `layout_ready` was absent when `install_export` was executed.  

**Unresolved Cases**:  
- The evidence does not explicitly confirm whether `layout_ready` is the sole prerequisite for `install_export` or if other components (e.g., `font_ready`, `text_ready`) are also required.  
- Alternative explanations (e.g., insufficient work units, incorrect tool ordering) are not ruled out but are less likely given the direct failure message.  

**Preserved Alternatives**:  
- The failure could stem from an untested dependency chain (e.g., `layout_ready` depends on another component).  
- The `missing_processing_prerequisite` error might relate to a different component (e.g., `pdf_ready`) not accounted for in the observed steps.  

**Actionable Guidance**:  
- Always verify `layout_ready` is installed before invoking `install_export`.  
- Use `inspect` to confirm available outputs before attempting critical installations.  
- Ensure runtime_ready and glyph_ready are installed via [reuse skill: install-runtime-glyph] before proceeding with font_ready-dependent tasks.
