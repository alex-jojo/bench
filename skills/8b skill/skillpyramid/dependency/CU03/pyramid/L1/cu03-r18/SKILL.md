---
name: dependency-cu03-cu03-r18
description: |
  Provisional Skill: Screen Installation Prerequisites with Runtime/Glyph Foundation
---

### Provisional Skill: Screen Installation Prerequisites with Runtime/Glyph Foundation  
**Supported Rules**:  
- **Dependency Rule**: Installing `screen_ready` requires prerequisite components (e.g., `layout_ready`, `text_ready`, or `runtime_ready`) to be installed first.  
- **Single-Use Constraint**: Installing a component with missing prerequisites voids the image and ends the order.  

**Observations**:  
- In the trajectory, `install_screen` failed with `missing_processing_prerequisite` after `font_ready`, `glyph_ready`, and `runtime_ready` were installed.  
- The starting stock included `runtime_ready`, but `layout_ready` or `text_ready` (common dependencies for screen rendering) were not installed.  

**Untested Possibility**:  
- The exact prerequisite for `screen_ready` may vary (e.g., `layout_ready` vs. `text_ready`). Further testing is needed to confirm dependencies.  

**Evidence Rules Out**:  
- Installing `screen_ready` without `layout_ready` or `text_ready` (or other required components) results in a failed installation.  

**Alternative Explanations**:  
- The failure could stem from unobserved dependencies (e.g., `export_ready` or `preview_ready`).  
- The `runtime_ready` component might not suffice as a standalone prerequisite for `screen_ready`.  

**Applicability**:  
This rule applies to work orders requiring `screen_ready` where dependencies are not explicitly listed. Always inspect available outputs before installing `screen_ready`.

## Workflow
1. [reuse skill: install-runtime-and-glyph | when: runtime_and_glyph_required | provides: runtime_ready, glyph_ready]
2. Confirm `runtime_ready` and `glyph_ready` are in available_outputs
3. Check if `layout_ready` or `text_ready` (or other required components) are present
4. Proceed with `install_screen` only if all prerequisites are satisfied

## Verification
Confirm `runtime_ready`, `glyph_ready`, and required dependencies (e.g., `layout_ready` or `text_ready`) are in available_outputs before attempting `install_screen`.

## Constraints / Guardrails
- Must install runtime and glyph foundations first (via reused skill)
- Installing `screen_ready` without required dependencies voids the image
- Cannot be used for components that do not require these foundational elements
- Reuse of `install-runtime-and-glyph` enforces consistent prerequisite installation
