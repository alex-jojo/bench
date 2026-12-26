---
name: dependency-cu07-cu07-r11
description: |
  Provisional Skill: **Preview Installation Dependency Chain**
---

### Provisional Skill: **Preview Installation Dependency Chain**  
**Supported Rules**:  
1. **Component Order**: To achieve `preview_ready`, install prerequisite components (`runtime`, `glyph`, `font`, `text`, `layout`, `screen`) in any valid sequence that satisfies their dependencies, followed by `install_preview`.  
2. **Submission Trigger**: Submit only when `preview_ready` is available and all required outputs are met.  
3. **Single-Use Constraint**: Installing a component that is already ready or missing prerequisites voids the image, so ensure all dependencies are installed before proceeding.  

**Observations**:  
- The trajectory installs components sequentially, but the instructions allow reordering of independent installations.  
- `preview_ready` is only achievable after installing `screen_ready` (step 6) and other components, implying dependencies not explicitly listed in the tools.  
- The final submission succeeds when `preview_ready` is available, confirming it as the required output.  

**Unresolved Cases**:  
- **Dependency Scope**: The example assumes `preview_ready` depends on `screen_ready` and others, but the tools do not specify explicit dependencies. Alternative explanations (e.g., `preview_ready` requiring `layout_ready` alone) remain possible.  
- **Order Flexibility**: While the trajectory installs components in a fixed sequence, the rules permit reordering independent installations. The evidence does not confirm whether all components are strictly prerequisite for `preview_ready`.  

**Caveats**:  
- A single trajectory cannot establish universal rules (e.g., "always install `runtime` first").  
- The success of this instance does not rule out scenarios where `preview_ready` could be achieved with fewer components or a different order.  

### Workflow  
1. [reuse skill: runtime-glyph-installation | when: preview installation requires runtime and glyph | provides: runtime_ready → glyph_ready sequence]  
2. Install `font_ready` using `install_font` after confirming `glyph_ready` is available.  
3. Install `text_ready` using `install_text` after confirming `font_ready` is available.  
4. Install `layout_ready` using `install_layout` after confirming `text_ready` is available.  
5. Install `screen_ready` using `install_screen` after confirming `layout_ready` is available.  
6. Install `preview_ready` using `install_preview` after confirming `screen_ready` is available.  

### Verification  
- Confirm `preview_ready` is available in `available_outputs`.  
- Ensure no irreversible failures occurred during installation.  

### Constraints / Guardrails  
- This sequence is critical for tasks requiring `preview_ready` dependencies.  
- Installing components without their prerequisites voids the image (per observed failures).  
- Do not reorder steps that violate dependency constraints.  

### Output  
Provides `preview_ready` for use in higher-level tasks.
