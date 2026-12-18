---
name: dependency-cu12-cu12-r15
description: |
  Provisional Skill: Sequential Component Installation for Raster Readiness with Glyph Reuse
---

### Provisional Skill: Sequential Component Installation for Raster Readiness with Glyph Reuse  
**Supported Rules:**  
1. **Dependency Order**: Install components in the sequence `runtime → glyph → font → text → raster` to ensure prerequisite availability for subsequent steps. This order aligns with the trajectory's success, where each step's output becomes a prerequisite for the next.  
2. **Submission Condition**: Submit only when `raster_ready` is explicitly present in `available_outputs`, confirmed by the terminal observation.  
3. **Single-Use Constraint**: Installing a component that is already ready (e.g., re-installing `runtime`) voids the image, so steps must avoid redundant actions.  

**Unresolved Cases:**  
- **Alternative Dependencies**: The trajectory assumes `raster` requires prior installations (e.g., `text`, `font`), but no explicit dependency rules are defined. Other orders (e.g., installing `raster` before `text`) might fail if dependencies are unmet.  
- **Work Unit Management**: The example uses 5 work units (11 → 6), but the optimal count depends on the number of required installations.  

**Observations:**  
- The trajectory successfully achieves `raster_ready` by installing components sequentially, with each step's output added to `available_outputs`.  
- The final submission is valid because `raster_ready` is present, and no irreversible failures occurred.  

**Rule Applicability:**  
This skill applies to work orders requiring `raster_ready` as the sole output, assuming component dependencies follow the observed sequence. It does not generalize to cases with differing dependency structures or additional required outputs.

## Workflow
1. Use `inspect` to confirm `runtime_ready` is available.  
2. [reuse skill: install-glyph | when: runtime_ready | provides: glyph_ready]  
3. Install `font_ready` using `install_font`.  
4. Install `text_ready` using `install_text`.  
5. Install `raster_ready` using `install_raster`.  
6. Submit when `raster_ready` is in `available_outputs`.

## Constraints / Guardrails
- Installing `glyph_ready` without `runtime_ready` voids the image.  
- This skill is atomic and cannot be reordered with other installations.  
- Reuse of `install-glyph` must occur before installing `font_ready`, `text_ready`, or `layout_ready`.
