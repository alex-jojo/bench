---
name: dependency-cu08-cu08-r12
description: |
  Provisional Skill: Preview Installation Prerequisites
---

### Provisional Skill: Preview Installation Prerequisites  
**Supported Rules:**  
- **Dependency Check:** Installing `preview_ready` requires prerequisite components from the shared atomic capability.  
- **Prerequisite Failure:** The trajectory demonstrates that installing `preview_ready` failed due to missing prerequisites, invalidating the candidate image.  
- **Independent Installations:** Components like `font_ready`, `glyph_ready`, and `text_ready` can be installed independently but do not suffice for `preview_ready`.  

**Observations:**  
- The sequence installed `glyph`, `font`, `text`, and `runtime` (starting stock), but `preview` failed at step 4 with a `missing_processing_prerequisite` error.  
- The available outputs before failure included `font_ready`, `glyph_ready`, `runtime_ready`, and `text_ready`, none of which are explicitly tied to `preview` in the tool descriptions.  

**Unresolved Cases:**  
- The exact prerequisite for `preview_ready` is untested (e.g., `layout_ready`, `raster_ready`, or a combination).  
- The failure could stem from resource exhaustion (e.g., work units) rather than missing components, though the trajectory shows sufficient units (11 → 7).  

**Alternative Explanations:**  
- The prerequisite might be a hidden dependency (e.g., `layout_ready` or `pdf_ready`).  
- The failure could stem from resource exhaustion (e.g., work units) rather than missing components, though the trajectory shows sufficient units (11 → 7).  

**Applicability:**  
This skill applies to workflows requiring `preview_ready`, emphasizing the need to verify prerequisites before installation. The example does not establish an "always" or "never" rule but highlights the necessity of checking dependencies.

[reuse skill: sequential-component-installation | when: preview installation prerequisites | provides: runtime_ready, glyph_ready, font_ready, text_ready, layout_ready, raster_ready, pdf_ready]

**Workflow**  
1. [reuse skill: sequential-component-installation | when: preview installation prerequisites | provides: runtime_ready, glyph_ready, font_ready, text_ready, layout_ready, raster_ready, pdf_ready]  
2. Attempt to install `preview_ready` using `install_preview`  
3. Verify `preview_ready` is in `available_outputs` or handle failure  

**Verification**  
Confirm `preview_ready` is in `available_outputs` after installation, or identify missing prerequisites from the shared atomic capability.  

**Constraints / Guardrails**  
- Must complete the shared atomic capability installation before attempting `preview_ready`  
- Missing prerequisites from the shared atomic capability causes irreversible failure  
- Work units must remain sufficient for both component installation and preview installation

**Output**  
All seven shared components (`runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, `layout_ready`, `raster_ready`, `pdf_ready`) ready for use in downstream tasks
