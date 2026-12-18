---
name: dependency-cu12-cu12-r11
description: |
  Sequential Component Installation for Preview Readiness with Glyph Reuse
---

### Provisional Skill: Sequential Component Installation for Preview Readiness  
**Supported Rules:**  
1. **Component Dependencies:** Install prerequisite components (e.g., `runtime`, `glyph`, `font`, `text`, `raster`, `screen`) before installing the target component (`preview`). This sequence ensures all intermediate outputs are available for the final installation.  
2. **Single-Use Installation:** Each installation tool must be used only once. Reinstalling a component voids the image and ends the order.  
3. **Submission Condition:** Submit only when `preview_ready` is in `available_outputs`.  

**Observations:**  
- The trajectory installs components sequentially, accumulating outputs (`runtime_ready`, `glyph_ready`, etc.) until `preview_ready` is achieved.  
- Each step increases `process_score` incrementally, indicating progressive progress toward the target.  
- The final submission succeeds when `preview_ready` is present, confirming it as the required output.  

**Unresolved Cases:**  
- **Alternative Orders:** The evidence does not rule out installing `preview` earlier or reordering non-sequential components (e.g., `install_print` or `install_export`). The observed path is one valid sequence, but others may also work.  
- **Implicit Dependencies:** The trajectory assumes `preview` requires prior components, but the rules do not explicitly state these dependencies.  

**Tested Possibility:**  
- Installing `preview` after prerequisite components (as shown) is valid and leads to success.  

**Ruled Out:**  
- Installing `preview` without prior components (e.g., skipping `runtime` or `font`) would void the image, as the trajectory shows no such attempt.  

**Note:** This skill applies to workflows requiring `preview_ready` as the final output, but alternative component orders may still be valid.

## Workflow  
1. Use `inspect` to confirm `runtime_ready` is available.  
2. [reuse skill: install-glyph | when: runtime_ready | provides: glyph_ready]  
3. Install `font_ready`, `text_ready`, `raster_ready`, and `screen_ready` in sequence.  
4. Execute `install_preview` to produce `preview_ready`.  

## Constraints / Guardrails  
- Installing `preview` without prior components (e.g., skipping `runtime` or `font`) voids the image.  
- The `install-glyph` reuse requires `runtime_ready` to be present before execution.  
- This skill maintains atomic steps for non-shared components while delegating glyph installation to the canonical skill.
