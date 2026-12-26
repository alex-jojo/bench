---
name: dependency-cu05-cu05-r05
description: |
  Ensures runtime_ready is installed before glyph_ready, leveraging a shared runtime installation capability
---

### Provisional Skill: Glyph Installation Dependency  
**Supported Rule**: Installing the `Runtime` component is a prerequisite for installing `Glyph`, as observed in this trajectory.  
**Applicability**: This rule applies when the target output is `glyph_ready` and no prior `runtime_ready` is available in `starting_stock`.  
**Observed Evidence**:  
- Step 1: `install_runtime` produced `runtime_ready`, which became available before `install_glyph` (step 3).  
- Step 3: `install_glyph` succeeded only after `runtime_ready` was present in `available_outputs`.  
- **Rules Out**: Installing `Glyph` without first installing `Runtime` (as seen in this case, attempting so would void the image).  

**Unresolved Cases**:  
- Alternative dependency chains (e.g., `Font` → `Glyph`) are not tested here.  
- No evidence confirms whether `Runtime` is universally required for `Glyph` or if this is an instance-specific constraint.  

**Action Guidance**:  
- Prioritize `install_runtime` before `install_glyph` when `glyph_ready` is the required output.  
- Verify `available_outputs` via `inspect` before installing `Glyph` to avoid irreversible failures.

### Purpose
Ensures `runtime_ready` is installed before attempting `glyph_ready`, leveraging a shared runtime installation capability.

### When to Use
Use when installing `glyph_ready` and `runtime_ready` is not already available in `available_outputs`.

### Inputs / Expected Context
- `starting_stock` contains no `runtime_ready` (as confirmed by skills requiring its installation)
- No prior `runtime` installation in `available_outputs`

### Workflow
1. [reuse skill: runtime-installation | when: install_runtime | provides: runtime_ready]
2. Verify `runtime_ready` is in `available_outputs` before proceeding to `install_glyph`

### Verification
Confirm `runtime_ready` appears in `available_outputs` after installation. Failure to install runtime voids the image (per skill r05 evidence).

### Constraints / Guardrails
- Single-use installation: Installing runtime when already present voids the image
- Required before: glyph, export, layout, pdf, print, raster, screen, text (as per multiple skills)
- No work unit cost for inspection, only for installation

### Output
`glyph_ready` component installed with guaranteed `runtime_ready` prerequisite
