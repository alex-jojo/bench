---
name: dependency-cu10-cu10-r18
description: |
  Skill: Screen Installation Prerequisites with Runtime Dependency
---

### Skill: Screen Installation Prerequisites  
**Supported Rules**:  
- **Prerequisite Dependency**: Installing `screen_ready` requires specific components not explicitly listed in the trajectory (e.g., `layout_ready`, `text_ready`, or `preview_ready`).  
- **Irreversible Failure**: Attempting to install `screen_ready` without meeting prerequisites voids the image and ends the order.  
- **Component Reuse**: Only missing components (not already in `available_outputs`) should be installed.  

**Observations**:  
- After installing `font_ready` and `glyph_ready`, `screen_ready` failed with a `missing_processing_prerequisite` error.  
- `runtime_ready` (from starting stock) and newly installed components (`font_ready`, `glyph_ready`) were present but insufficient for `screen_ready`.  
- The failure rules out installing `screen_ready` without additional prerequisites.  

**Unresolved Cases**:  
- **Untested Possibility**: The exact prerequisite(s) for `screen_ready` (e.g., `layout_ready`, `text_ready`, or others) remain unidentified.  
- **Alternative Explanation**: The failure could stem from unobserved dependencies (e.g., a missing component in `starting_stock` or an implicit dependency not listed in the tools).  

**Applicability**: This rule applies when `screen_ready` is the target output and prerequisites are unverified. Always inspect `available_outputs` before installing `screen_ready`.

## Workflow
1. [reuse skill: install-runtime | when: runtime_ready missing | provides: runtime_ready]  
2. Call `install_screen` to install the locked Screen component.  
3. Confirm `screen_ready` is added to available_outputs.
