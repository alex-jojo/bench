---
name: dependency-cu02-cu02-r06
description: |
  Provisional Skill: Glyph Installation Prerequisites with Runtime Dependency
---

### Provisional Skill: Glyph Installation Prerequisites with Runtime Dependency

**Observed Rule:**  
Installing the `preview_ready` component requires unmet prerequisites. The trajectory shows that attempting `install_preview` after installing `glyph`, `raster`, `font`, and `text` resulted in a `missing_processing_prerequisite` error, voiding the image. This establishes that `preview` depends on components not yet installed or inferred from the available outputs.

**Applicability:**  
- **Confirmed Dependency:** The failure to install `preview` indicates a missing prerequisite (e.g., `layout_ready`, `export_ready`, or another untested component).  
- **Untested Possibility:** Installing `layout` or `export` before `preview` might resolve the dependency.  
- **Evidence-Ruled-Out Case:** Installing `preview` without its required dependencies is invalid, as demonstrated by the irreversible failure in the trajectory.  

**Alternative Explanations:**  
- The missing prerequisite could be a component not installed in this trajectory (e.g., `layout` or `export`).  
- The foundational `runtime_ready` must be installed first via [reuse skill: runtime-installation-prerequisite | when: before any component installation | provides: runtime environment].  

**Preserved Scope:**  
Focus on delivering `glyph_ready` while avoiding invalid installations. Reorder steps to test dependencies (e.g., install `layout` before `preview`) if `preview` is required. Do not assume all components are independent.

## Inputs / Expected Context
- [reuse skill: runtime-installation-prerequisite | when: before any component installation | provides: runtime environment]
- No specific inputs required beyond the foundational runtime environment.

## Workflow
1. Ensure `runtime_ready` is available via the [reuse skill: runtime-installation-prerequisite | when: before any component installation | provides: runtime environment].
2. Execute `install_glyph` to produce `glyph_ready`.
3. Confirm `glyph_ready` is available via inspection.

## Verification
- `glyph_ready` must be available in the current image after installing `runtime_ready` and before attempting dependent operations.

## Constraints / Guardrails
- This installation is single-use. Reinstalling `glyph` after it is already ready will void the image.
- `runtime_ready` must be installed before any dependent component (including `glyph`) to avoid irreversible failure.

## Output
- `glyph_ready` (the glyph processing component, dependent on the foundational runtime environment)
