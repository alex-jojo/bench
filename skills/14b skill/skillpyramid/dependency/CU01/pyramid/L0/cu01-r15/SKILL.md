---
name: dependency-cu01-cu01-r15
description: |
  Provisional Skill: Raster Installation Prerequisites
---

### Provisional Skill: Raster Installation Prerequisites

**Supported Rule**:  
To install the `raster_ready` component, the `runtime_ready` and `glyph_ready` components must be installed first. This is inferred from the trajectory where installing `install_runtime` (producing `runtime_ready`) and `install_glyph` (producing `glyph_ready`) preceded the successful installation of `install_raster` (producing `raster_ready`). The order suggests a dependency chain: **Runtime → Glyph → Raster**.

**Applicability**:  
This rule applies to this specific instance, where the successful installation of `raster_ready` required prior completion of `runtime_ready` and `glyph_ready`. The trajectory confirms that attempting to install `raster_ready` without these prerequisites would have voided the image (as per the "missing prerequisite" rule in `common_instructions`).

**Unresolved Cases**:  
- **Untested Possibilities**: Other dependencies (e.g., `layout_ready`, `font_ready`) might also be required in different scenarios, but this trajectory does not test them.  
- **Alternative Explanations**: The observed order could reflect a specific supplier configuration rather than a universal rule. For example, `glyph_ready` might not be a strict prerequisite but was installed coincidentally. However, the irreversible failure rule implies that missing prerequisites would have blocked the `install_raster` step, which was not the case here.

**Preserved Inputs/Operations**:  
- Reuse of `runtime_ready` and `glyph_ready` as prerequisites for `raster_ready`.  
- Submission only after all required outputs (`raster_ready`) were confirmed.  

**Goal Scope**:  
This skill focuses on delivering `raster_ready` with minimal calls, adhering to the constraint of installing only missing components. It does not generalize beyond this instance.
