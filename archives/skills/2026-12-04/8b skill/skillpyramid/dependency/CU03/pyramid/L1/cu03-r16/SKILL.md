---
name: dependency-cu03-cu03-r16
description: |
  Skill: Raster Installation with Preview Dependency Caution
---

### Skill: Raster Installation with Preview Dependency Caution  
**Supported Rules:**  
1. **Required Output Focus:** Install only components necessary for the target output (`raster_ready`).  
2. **Prerequisite Validation:** Ensure all dependencies for a component are met before installation (e.g., `preview` may require unobserved components).  
3. **Single-Use Constraint:** Installing an already-ready component or one with missing prerequisites voids the image, ending the order.  

**Applicability:**  
- **Validated:** Installing `raster` after `layout`, `text`, `font`, `glyph`, and `runtime` is permissible if `raster_ready` is the sole required output.  
- **Unresolved:** The failure of `install_preview` (step 6) indicates a missing prerequisite, but the exact dependency (e.g., `export`, `print`, or an unlisted component) remains undetermined.  

**Untested Possibility:**  
- `preview` might require an uninstalled component (e.g., `export` or `screen`) or a specific installation order not observed in this trajectory.  

**Evidence Rules Out:**  
- Installing `preview` after `raster_ready` is invalid in this context due to a missing prerequisite, even though `raster_ready` was successfully installed.  

**Preserved Alternatives:**  
- In other scenarios, `preview` might install successfully if its dependencies are met.  
- The trajectory confirms that `raster_ready` can be achieved independently of `preview`, making it unnecessary for the task.  

**Action Guidance:**  
Avoid installing `preview` unless its prerequisites are explicitly confirmed. Prioritize the required output (`raster_ready`) and verify component readiness via `inspect` before proceeding.

## Workflow
1. [reuse skill: install-runtime-and-glyph | when: runtime_and_glyph_required | provides: runtime_ready, glyph_ready]
2. Install `raster` component using `install_raster` tool
3. Verify `raster_ready` is in available_outputs
4. If `preview` is required, inspect for missing prerequisites before installing
