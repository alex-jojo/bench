---
name: dependency-cu05-cu05-r02
description: |
  Export Installation Dependency with Runtime Prerequisite
---

### Provisional Skill: Export Installation Dependency with Runtime Prerequisite  
**Supported Rule**: Installing `export_ready` requires `runtime_ready` and `layout_ready` to be installed first.  
**Applicability**: This rule applies when attempting to install `export_ready` in an environment where either `runtime_ready` or `layout_ready` is not already present.  

**Observations**:  
- The trajectory failed during `install_export` with a `missing_processing_prerequisite` error.  
- At the time of failure, `layout_ready` was not in `available_outputs` (only `font_ready`, `glyph_ready`, and `runtime_ready` were present).  
- The failure confirms `layout_ready` is a prerequisite for `export_ready` in this context.  
- `runtime_ready` is a foundational prerequisite for `layout_ready` (per skill r05 evidence).  

**Unresolved Cases**:  
- Alternative dependencies (e.g., `text_ready`, `raster_ready`, or others) might also be required, but the evidence does not confirm or refute this.  
- The exact prerequisite for `export_ready` remains undetermined without further testing.  

**Note**: This rule is not universally applicable (e.g., other workflows might install `export_ready` without `layout_ready`), but the observed failure in this instance supports the necessity of both `layout_ready` and `runtime_ready` as prerequisites.  

[reuse skill: runtime-installation | when: runtime_ready not present | provides: runtime_ready]  

### Inputs / Expected Context  
- `starting_stock` contains no `runtime_ready` (as confirmed by skills requiring its installation)  
- No prior `runtime` installation in `available_outputs`  
- `layout_ready` may or may not be present depending on prior operations  

### Workflow  
1. Check if `runtime_ready` is in `available_outputs`  
2. If not, execute `runtime-installation` to produce `runtime_ready`  
3. Verify `runtime_ready` is in `available_outputs`  
4. Check if `layout_ready` is in `available_outputs`  
5. If not, install `layout_ready` via `install_layout`  
6. Proceed to install `export_ready` via `install_export`  

### Verification  
Confirm `runtime_ready` and `layout_ready` appear in `available_outputs` before attempting `install_export`. Failure to install runtime or layout voids the image (per skill r05 evidence).  

### Constraints / Guardrails  
- Single-use installation: Installing runtime when already present voids the image  
- Required before: `layout_ready` (which is required before `export_ready`)  
- No work unit cost for inspection, only for installation  
- `runtime_installation` must complete successfully before proceeding to layout installation  

### Output  
`export_ready` component installed and available for dependent workflows, contingent on successful runtime and layout installation
