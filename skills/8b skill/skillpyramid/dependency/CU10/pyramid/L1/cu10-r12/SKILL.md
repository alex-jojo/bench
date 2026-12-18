---
name: dependency-cu10-cu10-r12
description: |
  Skill: Preview Installation Prerequisites with Runtime Dependency
---

### Skill: Preview Installation Prerequisites with Runtime Dependency  
**Supported Rules**:  
- **Runtime Prerequisite**: Before installing `preview_ready`, ensure `runtime_ready` is installed via `[reuse skill: install-runtime | when: runtime_ready not present | provides: runtime_ready]`.  
- **Preview Installation Dependency**: The `install_preview` tool requires specific prerequisites (e.g., `layout_ready`, `raster_ready`, or other components) to succeed.  
- **Prerequisite Check**: Before attempting `install_preview`, verify that all required components (including `runtime_ready`) are installed.  
- **Single-Use Constraint**: Installing a component that is already present or missing prerequisites voids the image, ending the order.  

**Observations**:  
- The trajectory failed at `install_preview` due to a `missing_processing_prerequisite` (candidate voided).  
- Prior steps installed `glyph_ready`, `font_ready`, `text_ready`, and `runtime_ready` (from starting stock), but no evidence of `layout_ready` or `raster_ready`.  
- The failure rules out the possibility that `install_preview` could succeed without these missing components.  

**Unresolved Cases**:  
- The exact prerequisites for `install_preview` are not explicitly stated in the tools or trajectory.  
- Alternative explanations (e.g., `layout_ready` or `raster_ready` being required) remain untested but are inferred from the failure.  

**Applicability**:  
This skill applies to workflows requiring `preview_ready` as a target output. It emphasizes verifying dependencies before installation, avoiding premature steps that could void the image.

## Workflow
1. [reuse skill: install-runtime | when: runtime_ready not present | provides: runtime_ready]  
2. Verify `runtime_ready` is present in `available_outputs`.  
3. Check for required components (e.g., `layout_ready`, `raster_ready`) before attempting `install_preview`.  
4. If all prerequisites are met, proceed with `install_preview`.  

## Verification
- Confirm `runtime_ready` appears in `available_outputs`.  
- Ensure all required components (e.g., `layout_ready`, `raster_ready`) are installed.  
- Validate `preview_ready` is produced after successful installation.  

## Constraints / Guardrails
- Single-use: Installing components with missing prerequisites voids the image.  
- No work units consumed during `install_runtime` or prerequisite checks.  
- Must explicitly declare all required dependencies before proceeding.
