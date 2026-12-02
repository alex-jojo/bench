---
name: dependency-cu11-cu11-r03
description: |
  Font Installation Dependency with Runtime Reuse
---

### Provisional Skill: Font Installation Dependency  
**Supported Rule**: To achieve the required output `font_ready`, the installer must first install `runtime_ready` (via `install-runtime`) and `glyph_ready` components. This is inferred from the observed trajectory where installing these components prior to `font_ready` allowed the task to succeed.  

**Observations**:  
- The trajectory shows `install_runtime` (step 1) and `install_glyph` (step 2) were installed before `install_font` (step 3).  
- Each installation step added the corresponding output to `available_outputs`, and the final submission succeeded.  
- The starting stock had no pre-installed components, so all installations were necessary.  

**Unresolved Cases**:  
- **Alternative Explanation**: The order of installation (`runtime`, `glyph`, `font`) might not reflect dependencies but rather a procedural choice. The rules do not explicitly state dependencies between components, so this sequence could be arbitrary.  
- **Untested Possibility**: Future tasks might require different installation orders (e.g., installing `font` before `glyph` or `runtime`) without violating constraints. This case does not rule out such scenarios.  

**Applicability**: This rule applies to the specific instance where `font_ready` was achieved via prior `runtime` and `glyph` installations. It cannot be generalized as an absolute rule without further evidence.  

### Workflow
1. [reuse skill: install-runtime | when: runtime prerequisite | provides: runtime_ready]  
2. Use the `install_glyph` tool to install the locked Glyph component on the work image.  
3. Use the `install_font` tool to install the locked Font component on the work image.  
4. Confirm `font_ready` is added to `available_outputs` via inspection.  

### Verification
Check that `runtime_ready` (via `install-runtime`) and `glyph_ready` appear in `available_outputs` before proceeding to `font_ready`. This confirms the prerequisites are met for dependent components.  

### Constraints / Guardrails
- **Single-Use:** Installing `font_ready` without `runtime_ready` or `glyph_ready` voids the image.  
- **Prerequisite Enforcement:** `runtime_ready` must be installed via `install-runtime` before `glyph_ready` or `font_ready`.  
- **No Overlap:** This skill is strictly for installing `font_ready` after required prerequisites, not for managing dependencies outside its scope.
