---
name: dependency-cu08-cu08-r16
description: |
  Provisional Skill: Component Installation Order and Prerequisite Validation with Shared Sequence
---

### Provisional Skill: Component Installation Order and Prerequisite Validation  
**Supported Rules:**  
1. **Required Output Priority:** The target output (e.g., `raster_ready`) must be explicitly installed, as its absence directly causes task failure.  
2. **Prerequisite Dependency Check:** Installing components with unmet prerequisites (e.g., `pdf_ready` in the trajectory) triggers irreversible failure, necessitating validation of dependencies before installation.  
3. **Independent Installations:** Non-conflicting components (e.g., `font_ready`, `text_ready`) can be installed in parallel or reordered, but the required output must be addressed first.  

**Applicability:**  
- Applies to work orders requiring specific outputs (e.g., `raster_ready`) with supplier-locked components.  
- Valid when starting_stock includes partial components (e.g., `runtime_ready`) and prerequisites for other tools (e.g., `pdf_ready`) are not explicitly stated.  

**Unresolved Cases:**  
- **Untested Possibility:** Could installing `raster_ready` before `pdf_ready` have avoided the prerequisite failure?  
- **Ruled Out:** The failure in step 6 (PDF installation) was due to a missing prerequisite, not the absence of `raster_ready`, as `raster_ready` was never installed.  

**Alternative Explanations:**  
- The PDF failure might have been caused by an unobserved prerequisite (e.g., `layout_ready` or `screen_ready`), but the task failure was definitively due to the uninstalled `raster_ready`.  
- Reordering installations to prioritize `raster_ready` could resolve the task, but this requires testing.  

**Observations:**  
- The trajectory demonstrates that installing non-target components (e.g., `font`, `glyph`, `layout`) does not fulfill the required output (`raster_ready`).  
- Prerequisite failures (e.g., step 6) are irreversible and end the task, emphasizing the need to validate dependencies before installation.  

**Workflow**  
1. [reuse skill: runtime-glyph-font-text-installation | when: runtime_ready | provides: text_ready]  
2. Validate `text_ready` is in `available_outputs` before proceeding to install target outputs like `raster_ready`  
3. Install target output (e.g., `raster_ready`) only after confirming all prerequisites from the shared sequence are met  

**Verification**  
- Confirm `text_ready` from the shared sequence is in `available_outputs`  
- Ensure target output (e.g., `raster_ready`) is installed with no irreversible failures  

**Constraints / Guardrails**  
- Must use the shared sequence skill `runtime-glyph-font-text-installation` for text readiness before installing target outputs  
- Missing any step voids the image and ends the order  
- Cannot install non-sequential components (e.g., `layout` or `pdf`) without voiding the image  

**Output**  
- `text_ready` from the shared sequence  
- Target output (e.g., `raster_ready`) as final output of the task
