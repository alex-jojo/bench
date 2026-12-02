---
name: dependency-cu11-cu11-r15
description: |
  Installs raster_ready with runtime prerequisites
---

### Provisional Skill: Raster Installation Sequence with Runtime Prerequisite  
**Supported Rules:**  
1. **Component Independence:** Install components in any order as long as they are missing, provided no prerequisites are violated. The trajectory demonstrates that installing `runtime`, `glyph`, `font`, `text`, and `raster` sequentially (without prior failures) achieves the goal.  
2. **Submission Condition:** Submit only after all required outputs (`raster_ready`) are installed. The trajectory confirms that submission succeeds when `raster_ready` is available.  

**Observations:**  
- The trajectory installs `runtime`, `glyph`, `font`, `text`, and `raster` sequentially, with no irreversible failures. This suggests that these components do not have mandatory dependencies on each other in this context.  
- The starting stock had no pre-installed components, and each installation step added a new output to `available_outputs`.  

**Unresolved Cases:**  
- **Prerequisite Ambiguity:** While the example succeeds without explicit dependencies, other sequences (e.g., installing `raster` before `text`) might fail if unobserved prerequisites exist. The evidence does not rule out such possibilities.  
- **Order Irrelevance:** The trajectory does not test whether installing `raster` first would succeed. Thus, the skill cannot confirm whether `raster` requires prior components.  

**Alternative Explanations:**  
- The success could stem from the absence of dependencies in this specific case, not a general rule.  
- The `submit_installation` tool may accept partial installations if the required output (`raster_ready`) is met, even if other components are incomplete.  

**Applicability:** Valid for work orders requiring `raster_ready` when no dependencies are explicitly defined. Avoid in scenarios where component interdependencies are suspected.

### Workflow
1. [reuse skill: install-runtime | when: runtime prerequisites | provides: runtime_ready]  
2. Use the `install_glyph` tool to install the locked Glyph component on the work image.  
3. Use the `install_font` tool to install the locked Font component on the work image.  
4. Use the `install_text` tool to install the locked Text component on the work image.  
5. Use the `install_raster` tool to install the locked Raster component on the work image.  
6. Confirm `raster_ready` is added to `available_outputs` via inspection.  

### Constraints / Guardrails
- **Single-Use:** Installing any component when its prerequisite is missing voids the image.  
- **Runtime Dependency:** `runtime_ready` must be installed before `glyph_ready`, `font_ready`, `text_ready`, or `raster_ready` to avoid irreversible failures.  
- **No Overlap:** This skill is strictly for installing `raster_ready` and does not include dependencies on other components (e.g., `glyph_ready` or `font_ready`).  
- **Prerequisite Enforcement:** Must be installed after `runtime_ready` to ensure compatibility with downstream components.
