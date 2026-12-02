---
name: dependency-cu03-cu03-r17
description: |
  Sequential Component Installation for Screen Readiness with Reused Foundation
---

### Provisional Skill: Sequential Component Installation for Screen Readiness

**Supported Rules:**  
1. **Dependency Order:** To achieve `screen_ready`, install `runtime`, `glyph`, `font`, `raster` before `screen`. This sequence was observed in a successful trajectory.  
2. **Component Reuse:** Reuse outputs from prior installations (e.g., `runtime_ready` enables subsequent steps).  
3. **Submission Condition:** Submit only when all required outputs (`screen_ready`) are present, confirmed by `available_outputs` inclusion.  

**Applicability:**  
- Valid for work orders requiring `screen_ready` as the sole output.  
- Assumes no explicit dependency rules between components (e.g., `screen` may depend on `raster` or `font` implicitly).  

**Unresolved Cases:**  
- **Alternative Paths:** Could `screen_ready` be achieved without `runtime`, `glyph`, or `font`? The evidence does not rule this out, as dependencies are not explicitly defined.  
- **Order Flexibility:** The trajectory reordered installations, but success was tied to the observed sequence. Other orders may work, but this path is validated here.  

**Evidence-Ruled Out:**  
- Installing `screen` without prior components (e.g., skipping `raster`) would void the image, as seen in the context's "single-use" rule.  

**Preserved Alternatives:**  
- The trajectory’s success does not confirm dependencies; it only demonstrates one valid path. Other sequences (e.g., installing `screen` first) may fail or succeed based on hidden rules.  

**Note:** This skill is provisional and applies only to the observed case. Generalization requires further validation.

## Workflow
1. [reuse skill: install-runtime-and-glyph | when: runtime_required and glyph_required | provides: runtime_ready, glyph_ready]
2. [reuse skill: install_font | when: font_required | provides: font_ready]
3. [reuse skill: install_raster | when: raster_required | provides: raster_ready]
4. [reuse skill: install_screen | when: screen_required | provides: screen_ready]

## Verification
Confirm `runtime_ready`, `glyph_ready`, `font_ready`, `raster_ready`, and `screen_ready` are in available_outputs after installation.

## Constraints / Guardrails
- Must install runtime/glyph foundation before font/raster (observed dependency order)
- Installing any component with missing prerequisites voids the image
- Cannot be used for components that do not require these foundational elements
- Reuse of install-runtime-and-glyph is mandatory for this workflow
