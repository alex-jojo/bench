---
name: dependency-cu12-cu12-r05
description: |
  Glyph Installation Dependency on Runtime with Reuse
---

### Provisional Skill: Glyph Installation Dependency on Runtime with Reuse  
**Supported Rules:**  
- **Prerequisite Installation:** To install `glyph_ready`, the `runtime_ready` component must be installed first. This is inferred from the trajectory where installing `runtime_ready` (step 1) enabled the successful installation of `glyph_ready` (step 3) without voiding the image.  
- **Single-Use Constraint:** Installing a component with a missing prerequisite (e.g., installing `glyph_ready` before `runtime_ready`) would permanently void the image, as observed in the failure case when attempting to install without prerequisites.  

**Observations:**  
- The trajectory shows `runtime_ready` was installed first, followed by `glyph_ready`, resulting in a successful submission.  
- The `inspect` step confirmed `runtime_ready` was available before installing `glyph_ready`, aligning with the inferred dependency.  

**Unresolved Cases:**  
- **Alternative Dependencies:** Other components (e.g., `font_ready`, `text_ready`) might also be prerequisites for `glyph_ready`, but the evidence does not test this.  
- **Order Flexibility:** While the trajectory enforces `runtime_ready` first, the common instructions note that independent installations may be reordered. This case rules out installing `glyph_ready` without `runtime_ready`, but does not confirm if other orders (e.g., `glyph_ready` followed by `runtime_ready`) would fail.  

**Caveats:**  
- This skill applies to the specific instance where `glyph_ready` was installed successfully after `runtime_ready`. It does not establish a universal rule for all work orders.  
- The dependency may be specific to the supplier’s locked release rules, which are not fully documented in the context.  

**Actionable Guidance:**  
When installing `glyph_ready`, verify `runtime_ready` is available via inspection before proceeding. This avoids voiding the image and ensures compliance with the observed dependency.

## Workflow
1. Use `inspect` to confirm `runtime_ready` is available.  
2. [reuse skill: install-glyph | when: runtime_ready | provides: glyph_ready]  
3. Reuse `glyph_ready` as a prerequisite for higher-level tasks (e.g., `font_ready`, `text_ready`).  

## Constraints / Guardrails
- Installing `glyph_ready` without `runtime_ready` voids the image.  
- This skill is atomic and cannot be reordered with other installations.
