---
name: dependency-cu03-cu03-r14
description: |
  Provisional Skill: Print Installation Dependency Chain with Runtime/Glyph Foundation
---

### Provisional Skill: Print Installation Dependency Chain with Runtime/Glyph Foundation  
**Supported Rules:**  
1. **Foundation First:** [reuse skill: install-runtime-and-glyph | when: runtime_required | provides: runtime_ready, glyph_ready]  
   - Installs mandatory runtime and glyph components as foundational prerequisites for downstream dependencies.  
   - **Applicability:** Valid for all trajectories requiring print_ready through font/text workflows.  

2. **Prerequisite Order:** `install_font` → `install_raster` → `install_print` are required to install `print_ready`.  
   - Observed in trajectory: Steps 2–4 sequentially install these components, culminating in `print_ready` (step 4).  
   - **Applicability:** Valid for achieving `print_ready` in this instance.  

3. **Independent Legal Installations:** Components like `install_pdf` may be reordered or skipped if not required by the target output (`print_ready`).  
   - **Untested Possibility:** `install_pdf` might depend on uninstalled components (e.g., `layout_ready`, `text_ready`), but this is irrelevant to the task.  
   - **Evidence Rules Out:** `install_pdf` failure (step 5) does not invalidate prior steps, as the task only required `print_ready`.  

**Unresolved Cases:**  
- The failure of `install_pdf` (step 5) may indicate missing prerequisites (e.g., `layout_ready`), but this is unrelated to the task’s success.  
- No evidence confirms or denies whether `install_print` requires additional components beyond `font` and `raster`.  

**Preserved Alternatives:**  
- The sequence `font → raster → print` is sufficient for this task, but other dependency orders (e.g., `raster → font`) might also work.  
- `install_pdf` could succeed if its prerequisites are met, but this is outside the scope of the current target (`print_ready`).  

**Conclusion:** The trajectory confirms that installing `print_ready` requires prior installation of `font` and `raster`, with `runtime` and `glyph` as foundational prerequisites. The shared foundation ensures consistent dependency patterns across workflows.

## Inputs / Expected Context
- No pre-installed `runtime_ready` or `glyph_ready` (handled by foundation skill)
- Available work units for installation

## Verification
Confirm `print_ready` is in available_outputs after installation, with `runtime_ready`, `glyph_ready`, `font_ready`, and `raster_ready` as prerequisites.

## Constraints / Guardrails
- Must install foundation components before any downstream dependencies
- Installing any component with missing prerequisites voids the image
- Cannot be used for components that do not require these foundational elements
