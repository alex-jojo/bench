---
name: dependency-cu01-cu01-r18
description: |
  Skill: Screen Installation Prerequisites
---

### Skill: Screen Installation Prerequisites  
**Supported Rules**:  
- **Prerequisite Dependency**: Installing `screen_ready` requires specific components not explicitly listed in the trajectory (e.g., `layout_ready`, `text_ready`, or others).  
- **Single-Use Constraint**: Installing a component with missing prerequisites voids the image and ends the order.  
- **Observation-Based Reordering**: Independent installations (e.g., `install_glyph`, `install_raster`) can precede `install_screen`, but only if prerequisites are met.  

**Applicability**:  
- Valid when `screen_ready` is the required output and prerequisites (unknown in this case) are confirmed via `inspect`.  
- Irrelevant if the required output does not involve `screen_ready`.  

**Unresolved Cases**:  
- **Untested Possibility**: The exact prerequisites for `screen_ready` (e.g., `layout_ready`, `text_ready`, or others) are not specified in the evidence.  
- **Evidence Rules Out**: Installing `screen_ready` without verifying all prerequisites (e.g., missing `layout_ready`) leads to failure, as seen in the trajectory.  

**Preserved Alternatives**:  
- The failure could stem from unlisted dependencies (e.g., `layout_ready` or `text_ready`).  
- The starting stock’s `runtime_ready` may or may not be a prerequisite for `screen_ready`.  

**Action Guidance**:  
- Always inspect `available_outputs` before installing `screen_ready` to ensure all prerequisites are met.  
- Avoid installing `screen_ready` if `available_outputs` lack inferred dependencies.  

**Example**:  
In the trajectory, `install_screen` failed due to a missing prerequisite. This confirms that `screen_ready` cannot be installed without prior components (e.g., `layout_ready` or `text_ready`), even if not explicitly stated.
