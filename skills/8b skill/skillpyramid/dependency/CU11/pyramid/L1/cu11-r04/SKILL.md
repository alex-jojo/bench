---
name: dependency-cu11-cu11-r04
description: |
  Skill: Font Installation Dependency and Prerequisite Validation
---

### Skill: Font Installation Dependency and Prerequisite Validation  
**Supported Rules:**  
1. **Font Installation Requires Glyph**: The trajectory confirms that `install_font` succeeds only after `install_glyph` is completed (steps 1–2). This establishes a dependency chain where `glyph_ready` must precede `font_ready`.  
2. **Prerequisite Enforcement**: Installing `install_pdf` failed due to a `missing_processing_prerequisite` (step 4), indicating that components like PDF may depend on unmet requirements (e.g., `layout_ready`, `raster_ready`, or others not installed). This rules out installing PDF without its prerequisites in this context.  

**Unresolved Cases:**  
- **PDF Dependency Ambiguity**: The failure of `install_pdf` does not definitively rule out its installability in other scenarios where its prerequisites (e.g., `layout_ready`, `raster_ready`, or `print_ready`) are met.  
- **Independent Installations**: The trajectory allows reordering of independent installations (e.g., `install_text` after `install_font`), but dependencies like `glyph_ready` for `font_ready` must be strictly followed.  

**Observations Preserved:**  
- `install_font` succeeds when `glyph_ready` is available.  
- `install_pdf` failure is tied to unmet prerequisites, not the Font installation itself.  
- The starting stock included `runtime_ready`, which was not required for the Font task.  

This skill applies to workflows requiring sequential component installation with explicit dependencies, while preserving flexibility for untested prerequisites in other contexts.

## Workflow
1. [reuse skill: install-runtime-glyph-font-sequence | when: runtime → glyph → font foundation required | provides: sequential component readiness]
2. Verify `font_ready` is available in available_outputs
3. Attempt `install_font` if `glyph_ready` is present
4. Check for prerequisite failures in dependent components like `install_pdf`

## Constraints / Guardrails
- Depends on sequential foundation installation from `install-runtime-glyph-font-sequence`
- Must ensure `glyph_ready` is available before `install_font`
- PDF installation failures indicate unmet prerequisites, not Font installation issues
- Independent installations may reorder non-dependent components

## Output
Available_outputs containing runtime_ready, glyph_ready, and font_ready
