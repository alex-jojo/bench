---
name: dependency-cu11-cu11-r10
description: |
  Skill: Prerequisite Validation for PDF Installation with Runtime Readiness
---

### Skill: Prerequisite Validation for PDF Installation with Runtime Readiness  
**Supported Rules:**  
- **Install only missing components** required for `pdf_ready` (e.g., `layout_ready`, `text_ready`, or others).  
- **Dependency order matters**: Installing `pdf_ready` without prerequisites (e.g., `layout_ready` or `text_ready`) triggers a `missing_processing_prerequisite` failure.  
- **Reuse supplied outputs**: `runtime_ready` (from starting stock) is valid but insufficient alone.  

**Observations:**  
- `install_pdf` failed with `missing_processing_prerequisite` after installing `font_ready` and `glyph_ready`, indicating prerequisites were unmet.  
- `available_outputs` included `font_ready`, `glyph_ready`, and `runtime_ready` but not components like `layout_ready` or `text_ready` (common dependencies for PDF).  

**Unresolved Cases:**  
- **Untested possibility**: `pdf_ready` might depend on a non-listed component (e.g., `raster_ready` or `preview_ready`).  
- **Evidence rules out**: Prerequisites like `layout_ready` or `text_ready` were not installed, as they were not in `available_outputs` at failure.  

**Alternative Explanations:**  
- The failure could stem from an unlisted dependency (e.g., a hidden component or workflow step).  
- The order of installation (e.g., installing `font`/`glyph` before `layout`) might violate implicit dependencies.  

**Action Guidance:**  
Always inspect `available_outputs` and validate dependencies (e.g., `layout_ready`, `text_ready`) before installing `pdf_ready` to avoid irreversible failures.

### Workflow
1. [reuse skill: install-runtime | when: runtime prerequisite | provides: runtime readiness]  
2. Inspect `available_outputs` to confirm `runtime_ready` is present.  
3. Validate that `layout_ready` and `text_ready` (or other required dependencies) are available.  
4. Proceed to install `pdf_ready` only if all prerequisites are met.  

### Verification
- Confirm `runtime_ready` appears in `available_outputs` after step 1.  
- Ensure `layout_ready` and `text_ready` are present before installing `pdf_ready`.  

### Constraints / Guardrails
- **Single-Use:** Installing `runtime_ready` when it is already present or with missing prerequisites voids the image.  
- **No Overlap:** This skill strictly validates dependencies for `pdf_ready` and does not install components itself.  
- **Prerequisite Enforcement:** Must install `runtime_ready` via `install-runtime` before checking other dependencies to avoid irreversible failures.

### Output
Ensures `runtime_ready` is validated as a prerequisite for `pdf_ready` installation.
