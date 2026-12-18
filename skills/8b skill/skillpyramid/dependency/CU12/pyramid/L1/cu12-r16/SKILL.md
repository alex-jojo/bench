---
name: dependency-cu12-cu12-r16
description: |
  Sequential Component Installation for Raster Readiness with Glyph Reuse
---

### Sequential Component Installation for Raster Readiness with Glyph Reuse  
**Supported Rules:**  
1. **Dependency Chain:** Install `glyph`, `font`, `text`, `layout`, and `raster` components in sequence to achieve `raster_ready`. Each step builds prerequisites for subsequent installations.  
2. **Prerequisite Validation:** Installing `raster` without prior components (e.g., `layout`, `text`) voids the image.  
3. **Resource Management:** Each installation consumes one work unit; order must align with available outputs to avoid irreversible failures.  

**Observations:**  
- The trajectory successfully installs `raster_ready` by following the sequence of dependent components.  
- Failure in step 6 (installing `preview`) was due to unmet prerequisites, unrelated to `raster_ready`.  

**Unresolved Cases:**  
- `raster_ready` requires all prior components; no shortcut exists.  
- `preview` failure may involve unobserved dependencies (e.g., `pdf_ready`), but this is outside the required output scope.  

**Applicability:** Applies to work orders requiring `raster_ready` with explicit component dependencies. Avoid independent installations (e.g., `preview`) unless prerequisites are confirmed.

## Workflow
1. Use `inspect` to confirm `runtime_ready` is available.  
2. [reuse skill: install-glyph | when: runtime_ready | provides: glyph_ready]  
3. Proceed to install `font_ready`, `text_ready`, `layout_ready`, and `raster_ready` in sequence.  

## Constraints / Guardrails
- The `install-glyph` skill must be used exactly once with `runtime_ready` available.  
- This skill is atomic; reordering installations may cause irreversible failures.  
- Installing `raster` without all prior components (glyph, font, text, layout) permanently voids the image.
