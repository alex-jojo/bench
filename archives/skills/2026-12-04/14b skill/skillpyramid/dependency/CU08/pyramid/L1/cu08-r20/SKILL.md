---
name: dependency-cu08-cu08-r20
description: |
  Provisional Skill: Component Installation Prerequisite Validation (Delegates to Shared Process)
---

# Component Installation Prerequisite Validation

## Purpose
Delegate component installation prerequisite validation and sequential dependency management to the shared `prerequisite-validation-sequential-dependency-management` skill.

## When to Use
When installing components like `raster` that require unconfirmed prerequisites (e.g., `layout_ready`, `export_ready`) or verifying dependencies for components with unresolved dependency chains.

## Inputs / Expected Context
- Starting image with known `starting_stock` outputs (e.g., `runtime_ready`, `glyph_ready`).  
- Required output (e.g., `raster_ready`) to achieve.  
- Available tools for inspecting and installing components.  

## Workflow
1. [reuse skill: prerequisite-validation-sequential-dependency-management | when: installing components with dependencies | provides: prerequisite validation and dependency management]
2. Apply the standardized process to verify prerequisites for `raster` installation, including checking for `layout_ready` or `export_ready` dependencies.  
3. If prerequisites are unconfirmed, use the shared skill's inspection workflow to identify missing dependencies.  
4. Avoid installing `raster` unless prerequisites are explicitly resolved via the shared skill's process.  

## Verification
- Confirm prerequisites for `raster` via the shared skill's inspection process.  
- Ensure no irreversible failures occur by adhering to the shared skill's dependency resolution workflow.  
- Validate that the required output (e.g., `raster_ready`) is present in `available_outputs` after using the shared skill.  

## Constraints / Guardrails
- **No component installation** may proceed without verified prerequisites via the shared skill.  
- **Redundant installations** (e.g., reinstalling `runtime_ready`) void the image.  
- **Unresolved dependencies** (e.g., `raster`'s exact prerequisite) require explicit verification through the shared skill's inspection process.  

## Output
A completed work image with `raster_ready` installed if prerequisites are resolved, or a clear indication of missing dependencies via the shared skill's verification process.  

## Unresolved Cases
- The exact prerequisite for `raster` remains unspecified, but the shared skill's inspection process can identify missing dependencies.  
- No evidence confirms whether reordering installations (e.g., installing `layout` before `raster`) would resolve the failure, but the shared skill's workflow ensures sequential dependency resolution.  

## Preserved Alternatives
- The failure could stem from a missing component not listed in `available_outputs` (e.g., a hidden dependency), but the shared skill's inspection process will reveal such gaps.  
- The `missing_processing_prerequisite` error may apply to other components not tested in this trajectory, but the shared skill's process standardizes error detection.
