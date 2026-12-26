---
name: dependency-cu05-cu05-r07
description: |
  Provisional Skill: Layout Installation Dependency Chain with Runtime Reuse
---

### Provisional Skill: Layout Installation Dependency Chain  
**Supported Rules:**  
1. **Prerequisite Installation Order**: To achieve `layout_ready`, install components in an order that ensures all prerequisites (e.g., `text_ready`, `font_ready`, `glyph_ready`, `runtime_ready`) are available before installing `layout`. This is inferred from the observed success of installing these components sequentially, followed by `layout`, without voiding the image.  
2. **Independent Reordering**: If components are independent (e.g., `export_ready` or `preview_ready`), they may be reordered without affecting the outcome. However, this remains untested in the provided trajectory.  
3. **Single-Use Constraint**: Installing a component already present in `available_outputs` or with missing prerequisites voids the image. The observed trajectory avoided this by installing only missing components.  

**Unresolved Cases:**  
- **Alternative Orders**: The trajectory does not test whether installing `layout` before `text` or `font` would fail. While the rules allow reordering independent installations, the evidence does not confirm whether such an order would succeed.  
- **Unlisted Dependencies**: The trajectory assumes `layout` depends on `text`, `font`, etc., but the rules do not explicitly define these dependencies. Other workflows might require different components.  

**Observations:**  
- The successful installation of `layout_ready` required prior installation of `text_ready`, `font_ready`, `glyph_ready`, and `runtime_ready`.  
- The `submit_installation` step was valid because all required outputs (`layout_ready`) were available, and no prerequisites were missing.  

**Caveats:**  
- This example does not establish an "always" rule for the dependency chain. Other workflows might succeed with different orders if components are independent.  
- The absence of `export_ready` or `preview_ready` in the trajectory does not rule out their potential use in other scenarios.

### Workflow
1. [reuse skill: runtime-installation | when: installing layout | provides: runtime_ready]  
2. Install `text` via `install_text` to produce `text_ready`  
3. Install `font` via `install_font` to produce `font_ready`  
4. Install `glyph` via `install_glyph` to produce `glyph_ready`  
5. Install `layout` via `install_layout` to produce `layout_ready`  
6. Verify all required outputs (`layout_ready`) are available before submitting  

### Verification
Confirm `layout_ready` appears in `available_outputs` after installation. Ensure `runtime_ready` was properly installed via the reused skill before proceeding. Failure to install runtime voids the image (per skill r05 evidence).

### Constraints / Guardrails
- Single-use installation: Installing runtime when already present voids the image  
- Required before: glyph, text, font, layout (as per multiple skills)  
- No work unit cost for inspection, only for installation  
- Must use `runtime-installation` skill for runtime prerequisite

### Output
`layout_ready` component installed and available for dependent workflows
