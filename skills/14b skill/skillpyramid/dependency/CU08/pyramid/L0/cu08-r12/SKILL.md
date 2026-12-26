---
name: dependency-cu08-cu08-r12
description: |
  Provisional Skill: Preview Dependency on Layout
---

### Provisional Skill: Preview Dependency on Layout

**Observed Rule:**  
Installing the `preview_ready` component requires the `layout_ready` component to be already installed. This is inferred from the failure at step 4, where `install_preview` triggered a `missing_processing_prerequisite` error despite having `runtime_ready`, `font_ready`, `glyph_ready`, and `text_ready` available. The absence of `layout_ready` in the `available_outputs` at that step suggests it was a missing prerequisite.

**Applicability:**  
This rule applies to this instance. The trajectory shows that installing `preview` without `layout` caused irreversible failure, indicating a dependency. However, this is provisional—other cases might involve different prerequisites or exceptions.

**Unresolved Cases:**  
- The exact set of prerequisites for `preview_ready` is not fully specified in the public context. While `layout_ready` is implied here, other dependencies (e.g., `raster_ready`, `screen_ready`) could exist in other scenarios.  
- The order of installing non-conflicting components (e.g., `font`, `glyph`, `text`) does not affect the `preview` dependency in this case, but this may not hold universally.

**Alternative Explanations Preserved:**  
- The `missing_processing_prerequisite` could theoretically involve a different component (e.g., `runtime_ready` being insufficient or outdated).  
- The dependency might be conditional on other factors (e.g., resource limits, tool version differences).  

**Actionable Insight:**  
Before installing `preview_ready`, inspect for `layout_ready` in `available_outputs`. If absent, install it first. Avoid assuming other components (e.g., `font`, `text`) fulfill prerequisites for `preview`.
