---
name: dependency-cu07-cu07-r06
description: |
  Provisional Skill: Glyph Installation Feasibility with Runtime-Glyph Sequence Reuse
---

### Provisional Skill: Glyph Installation Feasibility  
**Supported Rules:**  
1. **Glyph Installation Dependency:** Installing `glyph_ready` requires `runtime_ready` (already supplied in starting_stock). This is confirmed by the successful installation of `glyph_ready` in step 1 without additional prerequisites.  
2. **Independent Installations:** Components like `font_ready`, `text_ready`, and `layout_ready` can be installed sequentially after `glyph_ready` without dependency conflicts, as observed in steps 2–4.  
3. **Preview Failure Prerequisite:** The failure of `install_preview` in step 5 (due to `missing_processing_prerequisite`) rules out the possibility of installing `preview_ready` without an unobserved dependency (e.g., a missing component or resource).  

**Unresolved Cases:**  
- The exact prerequisite for `preview_ready` remains unidentified. While `runtime_ready` and other components were present, the failure suggests an unlisted dependency or a resource constraint (e.g., work units).  
- The sequence of installing `font`, `text`, and `layout` before `preview` does not guarantee success, as the failure occurred despite these components being installed.  

**Alternative Explanations:**  
- The `preview_ready` installation might require a component not included in the available tools (e.g., `install_preview` depends on an external resource).  
- The failure could be tied to work unit limits (e.g., `preview_install` consumes a unit, reducing remaining calls).  

**Applicability:** This skill applies to work orders requiring `glyph_ready` with `runtime_ready` pre-installed. It does not establish a general rule for `preview_ready` installations but highlights the need to verify prerequisites for components with undefined dependencies.

### Workflow  
[reuse skill: runtime-glyph-installation | when: glyph installation required | provides: runtime and glyph readiness]  
1. Install `font_ready` using `install_font` after confirming `glyph_ready` is available.  
2. Install `text_ready` using `install_text` after confirming `font_ready` is available.  
3. Install `layout_ready` using `install_layout` after confirming `text_ready` is available.  
4. Attempt `install_preview` using `install_preview` with caution due to unresolved prerequisites.  

### Constraints / Guardrails  
- This sequence is critical for tasks requiring `glyph_ready` or `text_ready` dependencies.  
- Installing `glyph_ready` without `runtime_ready` voids the image (per observed failures).  
- Do not reorder steps; `runtime` must precede `glyph`.  
- Preview installation may fail due to unlisted dependencies or work unit constraints.
