---
name: dependency-cu11-cu11-r06
description: |
  Skill: Component Installation Dependency Verification with Runtime Prerequisite
---

### Skill: Component Installation Dependency Verification  
**Supported Rules**:  
- **Prerequisite Check**: Install a component only if all its required prerequisites are already present in `available_outputs`, including `runtime_ready`.  
- **Single-Use Constraint**: Installing a component that is already ready or has missing prerequisites voids the image and ends the order.  
- **Resource Management**: Track work units and remaining calls to avoid premature resource exhaustion.  

**Applicability**:  
- Applies to all installation tools (e.g., `install_print`, `install_export`).  
- Critical when installing components that depend on others (e.g., `install_print` may require `layout_ready` or `text_ready`).  

**Unresolved Cases**:  
- **Untested Possibility**: The failure of `install_print` could stem from an unobserved dependency (e.g., a hidden prerequisite like `raster_ready` or a version-specific requirement).  
- **Evidence Rules Out**: The failure was explicitly attributed to a "missing_processing_prerequisite," ruling out resource exhaustion or incorrect tool usage.  

**Observations**:  
- `install_glyph` succeeded without prerequisites, confirming `glyph_ready` is independent.  
- `install_print` failed despite prior installations of `font_ready`, `layout_ready`, and `text_ready`, indicating a dependency not met in this trajectory.  
- The task’s required output (`glyph_ready`) was achieved, but the episode failed due to an unrelated dependency issue in `install_print`.  

**Preserved Alternatives**:  
- The `install_print` failure may involve a prerequisite not listed in the public context (e.g., a non-mentioned component like `raster_ready`).  
- The order of installations (e.g., `install_layout` before `install_print`) may influence success, but this is unverified.  

**Action Guidance**:  
- Use `inspect` to verify `available_outputs` before installing components.  
- Prioritize components with known dependencies to avoid voiding the image.  
- Submit only when all required outputs (e.g., `glyph_ready`) are confirmed, even if other components fail.  

[reuse skill: install-runtime | when: runtime_ready not present | provides: runtime_ready]
