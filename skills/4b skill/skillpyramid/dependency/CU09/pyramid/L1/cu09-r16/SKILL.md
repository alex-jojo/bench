---
name: dependency-cu09-cu09-r16
description: |
  **Skill Output:**
---

**Skill Output:**  
The trajectory demonstrates that installing the `raster` component failed due to a missing prerequisite, despite all other components (`glyph`, `font`, `text`, `layout`, `screen`) being successfully installed. The observed failure (`missing_processing_prerequisite`) confirms that `raster_ready` cannot be achieved without an untested prerequisite (e.g., a dependency not listed in the starting stock or previously installed components).  

**Key Observations:**  
- **Installed Components:** `glyph_ready`, `font_ready`, `text_ready`, `layout_ready`, `screen_ready`, and `runtime_ready` were successfully installed prior to attempting `raster`.  
- **Failure Cause:** The `install_raster` action was voided due to a missing prerequisite, indicating an untested dependency (e.g., a tool or output not explicitly mentioned in the rules).  
- **Rules Ruled Out:** `raster_ready` cannot be installed without its prerequisite, which is not identified in the trajectory.  

**Unresolved Cases:**  
- The exact prerequisite for `raster_ready` remains unconfirmed, as the failure occurred during installation without explicit evidence of a missing component.  
- The dependency could be a hidden prerequisite (e.g., a tool not listed in the available outputs) or an unmet condition from earlier steps.  

**Provisional Skill:**  
Install `raster` only after verifying all prerequisites (including unlisted dependencies) are met. If `raster` fails, investigate for missing tools or conditions not explicitly documented in the starting stock or rules.

# dependency-cu09-cu09-r16

## Purpose
Provide a standardized sequence for installing components in a required order to ensure all prerequisites are met for a target output, with validation for unlisted dependencies.

## When to Use
When a work order requires installing components in a specific dependency chain to achieve a required output, particularly when unlisted prerequisites may cause failures.

## Inputs / Expected Context
- A target output that depends on a sequence of components
- The list of components required to be installed in order
- Available outputs from the current image
- A confirmed prerequisite list (including unlisted dependencies) for the final component

## Workflow
1. [reuse skill: sequential-component-installation | when: required output dependencies | provides: component installation sequence]
2. Verify the final component in the sequence is ready
3. If `raster_ready` fails, investigate for missing tools or conditions not explicitly documented in the starting stock or rules
4. Submit the work order when all required outputs are achieved

## Verification
- All components in the sequence must be installed in the specified order
- The final component in the sequence must be ready
- The required output must be present in available_outputs
- `raster_ready` must pass validation without unlisted prerequisites

## Constraints / Guardrails
- Missing any component in the sequence voids the image
- Components must be installed in the exact order specified
- Install only missing components needed for the required output
- Submit only when all required outputs are ready
- Validate unlisted prerequisites before attempting `raster_ready`

## Output
A successfully installed sequence of components that meets the required output dependencies, with resolution for unlisted prerequisites causing failures
