---
name: dependency-cu07-cu07-r10
description: |
  Manages PDF installation dependencies after runtime-glyph sequence
---

# Dependency Management for PDF Installation with Runtime-Glyph Sequence  
**Supported Rules:**  
- **Prerequisite Check:** Install PDF (`install_pdf`) only after ensuring all required components (e.g., `layout_ready`, `text_ready`, or others) are installed.  
- **Order Sensitivity:** Installation order matters; missing prerequisites (e.g., `layout_ready`) invalidate the image and terminate the task.  
- **Reuse Supplies:** Leverage existing components like `runtime_ready` from `starting_stock` but verify if they suffice for downstream dependencies.  

**Applicability:**  
- Valid for tasks requiring `pdf_ready` as the final output.  
- Applicable when `install_pdf` fails due to unmet prerequisites, as observed in the trajectory.  

**Unresolved Cases:**  
- **Untested Possibility:** The exact missing prerequisite for `install_pdf` (e.g., `layout_ready`, `text_ready`, or another component) remains undetermined.  
- **Evidence Rules Out:** The failure was not due to `runtime_ready` (already present) or `font_ready/glyph_ready` (installed prior to the failed attempt).  

**Preserved Alternatives:**  
- The task might succeed if `layout_ready` or `text_ready` is installed before `install_pdf`.  
- The failure could also stem from an unlisted dependency or a prerequisite not explicitly tied to the listed tools.  

**Observations:**  
- `install_pdf` failed at Step 4 with `missing_processing_prerequisite`, despite `runtime_ready`, `font_ready`, and `glyph_ready` being available.  
- The trajectory demonstrates that incomplete dependency chains invalidate the image, necessitating reordering or additional installations.

## Workflow  
1. [reuse skill: runtime-glyph-installation | when: runtime_ready prerequisite | provides: runtime_ready/glyph_ready]  
2. Verify `runtime_ready` and `glyph_ready` are available in `available_outputs`.  
3. Check if `layout_ready` or `text_ready` (or other required components) are installed.  
4. If all prerequisites are met, proceed with `install_pdf`.  
5. If any prerequisite is missing, re-evaluate dependency chain and retry.  

## Constraints / Guardrails  
- This sequence is critical for tasks requiring `glyph_ready` or `text_ready` dependencies.  
- Installing `glyph_ready` without `runtime_ready` voids the image (per observed failures).  
- Do not reorder steps; `runtime` must precede `glyph`.  
- The reuse of `runtime-glyph-installation` ensures atomic sequence integrity for downstream dependencies.
